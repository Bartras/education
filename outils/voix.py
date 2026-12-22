"""Enregistre la voix de l'escargot : python outils/voix.py phrases.json DOSSIER_MODELE

pip install onnxruntime phonemizer-fork espeakng-loader numpy ; ffmpeg avec rubberband.
Modèle : vits-piper-fr_FR-siwis-medium (https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models).
Les fichiers déjà présents dans voix/ ne sont pas refaits. HAUTEUR règle le côté « petit personnage ».
"""
import glob, json, os, re, subprocess, sys
import espeakng_loader, numpy as np, onnxruntime as ort, phonemizer
from phonemizer.backend.espeak.wrapper import EspeakWrapper

HAUTEUR = 1.18
EspeakWrapper.set_library(espeakng_loader.get_library_path())
EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
modele = glob.glob(sys.argv[2] + '/*.onnx')[0]
conf, session = json.load(open(modele + '.json')), ort.InferenceSession(modele)
sons = conf['phoneme_id_map']
coupe = 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,'
filtre = f'{coupe}{coupe}rubberband=pitch={HAUTEUR},alimiter=limit=0.95:level=0,apad=pad_dur=0.05'
os.makedirs('voix', exist_ok=True)
for fichier, texte in json.load(open(sys.argv[1])).items():
    if os.path.exists(fichier): continue
    p = phonemizer.phonemize(texte if texte[-1] in '.!?,' else texte + '.', 'fr-fr', preserve_punctuation=True, with_stress=True)
    ids = [1, 0] + [i for c in re.sub(r'\(..?-?..?\)', '', p).strip() if c in sons for i in sons[c] + [0]] + [2]
    onde = session.run(None, {'input': np.array([ids], np.int64), 'input_lengths': np.array([len(ids)], np.int64),
                              'scales': np.array([.4, 1.15, .5], np.float32)})[0].squeeze()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(conf['audio']['sample_rate']), '-ac', '1', '-i', '-',
                    '-af', filtre, '-c:a', 'libmp3lame', '-b:a', '40k', '-map_metadata', '-1', fichier], input=onde.astype('float32').tobytes(), check=True)
