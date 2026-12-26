"""Publie les voix enregistrées dans le jeu : python3 outils/publier_voix.py ADRESSE_DU_GIST

Lit le gist rempli par le menu « Enregistrer les voix », coupe les silences, règle le volume et écrit voix/perso/.
Ne jamais noter l'adresse du gist dans ce dépôt, qui est public. Un fichier .json {nom: {content}} est aussi accepté. Demande ffmpeg.
"""
import base64, hashlib, html, json, os, re, subprocess, sys

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'voix', 'perso')


def lire(source):
    if source.endswith('.json'):
        return [json.loads(f['content']) for f in json.load(open(source)).values()]
    page = subprocess.run(['curl', '-sf', source + '.js'], capture_output=True, text=True, check=True).stdout
    texte = ''.join(re.findall(r"document\.write\('(.*)'\)", page))
    for a, b in (('\\n', '\n'), ('\\"', '"'), ("\\'", "'"), ('\\/', '/'), ('\\`', '`'), ('\\$', '$'), ('\\\\', '\\')):
        texte = texte.replace(a, b)
    return [json.loads('\n'.join(html.unescape(re.sub('<[^>]+>', '', c)) for c in re.findall(r'js-file-line[^>]*>(.*?)</td>', bloc, re.S)))
            for bloc in texte.split('class="gist-file"')[1:]]


os.makedirs(DOSSIER, exist_ok=True)
chemin = os.path.join(DOSSIER, 'liste.json')
liste = json.load(open(chemin)) if os.path.exists(chemin) else {}
for v in lire(sys.argv[1]):
    son = base64.b64decode(''.join(v['son']))
    # Le nom dépend du contenu : une voix refaite change de nom, les téléphones ne gardent donc pas l'ancienne.
    nom = hashlib.sha256(son).hexdigest()[:12] + '.mp3'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '-', '-af',
                    f"atrim={v['debut']}:{v['fin']},asetpts=PTS-STARTPTS,volume={v['gain']},alimiter=limit=0.95:level=0,afade=t=in:d=0.01",
                    '-ac', '1', '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '64k', '-map_metadata', '-1', os.path.join(DOSSIER, nom)], input=son, check=True)
    ancien = liste.get(v['cle'])
    liste[v['cle']] = nom
    if ancien and ancien not in liste.values(): os.remove(os.path.join(DOSSIER, ancien))
json.dump(dict(sorted(liste.items())), open(chemin, 'w'), ensure_ascii=False, indent=1)
print(len(liste), 'morceaux publiés')
