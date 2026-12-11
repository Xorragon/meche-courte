// Assemble lang-en.js : traductions des fichiers en*.tsv (numéros de cands0.json, ou nN de new.json) + entrées ajoutées à la main.
// Les noms des persos ne sont jamais traduits (retirés du dictionnaire).
const fs = require('fs');
const K0 = require('./cands0.json'), KN = require('./new.json');
const src = fs.readFileSync('/home/claude/meche-courte/jeu.html', 'utf8');
const chSrc = src.slice(src.indexOf('const CHARS = ['), src.indexOf('];', src.indexOf('const CHARS = [')));
const names = new Set([...chSrc.matchAll(/\{ key: '[\w-]+', name: '((?:[^'\\]|\\.)+)'/g)].map(m => m[1].replace(/\\'/g, "'")));
const D = {}, bad = [];
for (const f of fs.readdirSync('.').filter(f => /^en\d+\.tsv$/.test(f)).sort()) {
  for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    const t = line.indexOf('\t'), id = line.slice(0, t), en = line.slice(t + 1);
    const key = id[0] === 'n' ? KN[+id.slice(1)] : id[0] === '=' ? null : K0[+id];
    if (key === undefined) { bad.push(f + ':' + id); continue; }
    // les {n} doivent correspondre (on peut en retirer, pas en inventer)
    const ks = new Set((key.match(/\{\d+\}/g) || [])); for (const p of en.match(/\{\d+\}/g) || []) if (!ks.has(p)) bad.push(f + ':' + id + ' ' + p);
    D[key] = en;
  }
}
// entrées écrites directement : clé FR → EN
for (const line of fs.readFileSync('extra.tsv', 'utf8').split('\n')) { if (!line.trim()) continue; const [fr, en] = line.split('\t'); D[fr] = en; }
// rangs (« Or II », « Platine I »…)
const RK = { Bronze: 'Bronze', Argent: 'Silver', Or: 'Gold', Platine: 'Platinum', Diamant: 'Diamond', 'Maître': 'Master' };
for (const [fr, en] of Object.entries(RK)) for (const d of ['I', 'II', 'III']) D[`${fr} ${d}`] = `${en} ${d}`;
names.delete('Artificier');   // perso retiré : le mot sert pour « Artificier niveau 11 »
for (const n of names) if (D[n] !== undefined && D[n] !== n) { delete D[n]; }
for (const k of Object.keys(D)) if (D[k] === k) delete D[k];
fs.writeFileSync('/home/claude/meche-courte/lang-en.js', '// Bomzo : traductions anglaises (clé = texte français affiché ; {0}, {1}… = morceaux variables). Voir i18n.js.\nwindow.I18N_EN = ' + JSON.stringify(D, null, 0).replace(/","/g, '",\n"') + ';\n');
console.log('entrées', Object.keys(D).length, 'persos', names.size, 'erreurs', bad.join(' ') || 'aucune');
