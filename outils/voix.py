"""Enregistre la voix de l'escargot : python outils/voix.py phrases.json DOSSIER_SUPERTONIC DOSSIER_WHISPER

pip install sherpa-onnx numpy ; ffmpeg.
Modèles : sherpa-onnx-supertonic-3-tts-int8-2026-05-11 (https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models)
et sherpa-onnx-whisper-small (https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models).
Les fichiers déjà présents dans voix/ ne sont pas refaits. Chaque phrase est transcrite et refaite jusqu'à 4 fois si elle est mal comprise.
Quelques mots passent mieux réécrits à la main avant l'enregistrement : « dizuit » pour 18, « Huit ! » pour 8, « Vin. » pour 20.
"""
import difflib, json, os, re, subprocess, sys
import numpy as np, sherpa_onnx as so

VOIX, VITESSE = 1, .85
D, W = sys.argv[2] + '/', sys.argv[3] + '/small-'
N = 'zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt'.split()
for d in ('vingt', 'trente'):
    if d == 'trente': N.append(d)
    N += [d + (' et un' if i == 1 else '-' + N[i]) for i in range(1, 10)]
N += ['quarante', 'quarante et un', 'quarante-deux']
lettres = lambda s: re.sub(r'\d+', lambda m: N[int(m[0])] if int(m[0]) < len(N) else m[0], s)
norme = lambda s: re.sub(r'[^a-zàâçéèêëîïôûùœ]+', '', lettres(s).lower())

tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=os.cpu_count(), supertonic=so.OfflineTtsSupertonicModelConfig(
    duration_predictor=D + 'duration_predictor.int8.onnx', text_encoder=D + 'text_encoder.int8.onnx', vector_estimator=D + 'vector_estimator.int8.onnx',
    vocoder=D + 'vocoder.int8.onnx', tts_json=D + 'tts.json', unicode_indexer=D + 'unicode_indexer.bin', voice_style=D + 'voice.bin'))))
oreille = so.OfflineRecognizer.from_whisper(encoder=W + 'encoder.int8.onnx', decoder=W + 'decoder.int8.onnx', tokens=W + 'tokens.txt', language='fr', num_threads=os.cpu_count())
reglage = so.GenerationConfig()
reglage.sid, reglage.speed, reglage.num_steps, reglage.extra = VOIX, VITESSE, 12, {'lang': 'fr'}


def note(texte, onde, sr):
    q = oreille.create_stream()
    q.accept_waveform(sr, np.concatenate([np.zeros(sr // 4, np.float32), onde, np.zeros(int(sr * 1.2), np.float32)]))
    oreille.decode_stream(q)
    return difflib.SequenceMatcher(None, norme(texte), norme(q.result.text)).ratio()


coupe = 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,'
filtre = f'{coupe}{coupe}volume=1.3,alimiter=limit=0.95:level=0,apad=pad_dur=0.05'
os.makedirs('voix', exist_ok=True)
for fichier, texte in json.load(open(sys.argv[1])).items():
    if os.path.exists(fichier): continue
    dit, essais = lettres(texte), []
    if dit[-1] not in '.!?,': dit += '.'
    for _ in range(4):
        a = tts.generate(dit, reglage)
        onde = np.array(a.samples, dtype='float32')
        essais.append((note(texte, onde, a.sample_rate), onde))
        if essais[-1][0] >= .95: break
    qualite, onde = max(essais, key=lambda e: e[0])
    if qualite < .95: print(f'{qualite:.2f} {texte}')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(a.sample_rate), '-ac', '1', '-i', '-', '-af', filtre,
                    '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', '-map_metadata', '-1', fichier], input=onde.tobytes(), check=True)
