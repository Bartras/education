// Liste toutes les phrases que le jeu peut dire, en tirant des questions au hasard.
// Usage : servir le site sur le port 8000, puis `npx playwright install chromium && node outils/phrases.js > phrases.json`
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto('http://localhost:8000/');
  const r = await p.evaluate(() => {
    const S = {};
    const add = t => phrases(t).reduce((n, x) => { const f = fichierVoix(x); return S[f] ? n : (S[f] = x, true); }, false);
    for (let i = 1; i <= 42; i++) add(String(i));
    ['Bravo !', 'Oui !', 'Super !', 'Bien joué !', 'Presque ! On regarde ensemble.', "Gagné ! L'escargot a mangé sa salade."].forEach(add);
    for (const J of Object.values(JEUX)) for (const N of Object.values(J.niveaux)) for (const T of Object.values(J.types)) {
      for (let vide = 0; vide < 2500;) {
        const q = T.cree(N); let neuf = add(q.texte);
        if (q.lus) q.choix.forEach(c => { neuf = add(c.nom) || neuf; });
        if (q.ordre) neuf = add(q.phrase) || neuf;
        else {
          const s = document.createElement('div'), bon = document.createElement('button');
          s.innerHTML = q.scene; bon.innerHTML = q.choix.find(c => c.ok)?.html || '';
          neuf = add(q.corrige(s, bon).phrase) || neuf;
        }
        vide = neuf ? 0 : vide + 1;
      }
    }
    return S;
  });
  console.log(JSON.stringify(r, null, 1));
  await b.close();
})();
