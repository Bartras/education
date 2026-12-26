"""Publie les voix enregistrées dans le jeu : python3 outils/publier_voix.py ADRESSE_DU_GIST

Lit le gist rempli par le menu « Enregistrer les voix », convertit les sons en mp3 et écrit voix/perso/. Le jeu coupe lui-même les silences et règle le volume.
Ne jamais noter l'adresse du gist dans ce dépôt, qui est public. Un fichier .json {nom: {content}} est aussi accepté. Demande ffmpeg.
"""
import base64, hashlib, io, json, os, re, subprocess, sys, zipfile

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'voix', 'perso')


def lire(source):
    if source.endswith('.json'):
        return [json.loads(f['content']) for f in json.load(open(source)).values()]
    # L'archive du gist : sa page web coupe le contenu au-delà de 1 Mo.
    archive = subprocess.run(['curl', '-sfL', source + '/archive/HEAD.zip'], capture_output=True, check=True).stdout
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        return [json.loads(z.read(n)) for n in z.namelist() if re.search(r'voix-[0-9a-f]{8}\.json$', n)]


os.makedirs(DOSSIER, exist_ok=True)
chemin = os.path.join(DOSSIER, 'liste.json')
liste = json.load(open(chemin)) if os.path.exists(chemin) else {}
for v in lire(sys.argv[1]):
    son = base64.b64decode(''.join(v['son']))
    # Le nom dépend du contenu : une voix refaite change de nom, les téléphones ne gardent donc pas l'ancienne.
    nom = hashlib.sha256(son).hexdigest()[:12] + '.mp3'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '-', '-ac', '1', '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '64k', '-map_metadata', '-1', os.path.join(DOSSIER, nom)], input=son, check=True)
    ancien = liste.get(v['cle'])
    liste[v['cle']] = nom
    if ancien and ancien not in liste.values(): os.remove(os.path.join(DOSSIER, ancien))
json.dump(dict(sorted(liste.items())), open(chemin, 'w'), ensure_ascii=False, indent=1)
print(len(liste), 'morceaux publiés')
