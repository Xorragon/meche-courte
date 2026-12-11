// Extrait les textes visibles de jeu.html : texte HTML, attributs, littéraux JS, gabarits `${}` et concaténations 'a' + x + 'b'.
// Les morceaux variables deviennent {0}, {1}… ; les chaînes avec des balises sont coupées en morceaux de texte.
// Sortie : cands.json = [clé, …] (sans doublons), dans l'ordre du fichier.
const fs = require('fs'), acorn = require('/opt/npm-tools/node_modules/acorn'), walk = require('/opt/npm-tools/node_modules/acorn-walk');
const src = fs.readFileSync(process.argv[2], 'utf8');
const out = new Map();
const CODEY = /^(?![A-ZÉÀÈÇ][a-zà-ÿ]+$)[\w$.-]+$|^#[\w-]|^\.[\w-]|=>|[{};]|^\s*$|^(?:rgba?|hsla?)\(|^\d|px\b|^data:|^https?:|\.(png|svg|js|json|mp3|ogg)$/;
const FRW = /[éèêëàâçùûôîïœÉÈÊÀÇÔ]|\b(le|la|les|des|du|de|une?|ton|ta|tes|ta|ses|son|sa|pour|avec|sans|est|pas|joueurs?|partie|parties|bombes?|manches?|ordis?|perso|persos|niveau|clique|appuie|touche|jouer|rejouer|quitter|retour|classement|défi|campagne|amis?|groupe|rang|victoire|défaite|gagné|perdu|vague|cibles?|caisses?|bonus|vies?|points?|et|ou|en|au|aux|sur|dans|qui|que|plus|moins|tout|tous|toutes?|encore|déjà|chez|contre|entre)\b/i;
function add(k) {
  k = k.replace(/\s+/g, ' ').trim();
  if (k.length < 2 || !/[A-Za-zÀ-ÿ]/.test(k.replace(/\{\d+\}/g, ''))) return;
  const bare = k.replace(/\{\d+\}/g, '');
  if (CODEY.test(bare.trim()) && !/[éèàçê]/.test(bare)) return;
  if (!FRW.test(bare) && !/^[^a-z]*[A-ZÉÀÈÇ][a-zà-ÿ'’]+/.test(bare.trim())) return;
  out.set(k, (out.get(k) || 0) + 1);
}
// texte avec balises → morceaux entre balises, placeholders renumérotés
function addMarkup(s) {
  if (!/<[a-z\/!]/i.test(s)) { add(s); return; }
  for (let seg of s.split(/<[^>]*>/)) {
    let n = 0; seg = seg.replace(/\{\d+\}/g, () => `{${n++}}`);
    seg = seg.replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#39;|&apos;/g, "'").replace(/&quot;/g, '"');
    add(seg);
  }
  for (const m of s.matchAll(/(?:title|placeholder|aria-label|alt)="([^"]+)"/g)) add(m[1]);
}
// ---- HTML hors scripts et styles
const html = src.replace(/<script[\s\S]*?<\/script>|<style>[\s\S]*?<\/style>/g, '');
addMarkup(html);
// ---- JS
const scripts = [...src.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).join('\n;\n');
const ast = acorn.parse(scripts, { ecmaVersion: 'latest', sourceType: 'script', allowHashBang: true });
const inConcat = new Set();
// a + b + c : une seule clé avec {n} pour les morceaux non texte
function flat(node, parts) {
  if (node.type === 'BinaryExpression' && node.operator === '+') { flat(node.left, parts); flat(node.right, parts); }
  else if (node.type === 'Literal' && typeof node.value === 'string') { parts.push({ s: node.value }); inConcat.add(node); }
  else if (node.type === 'TemplateLiteral') { tpl(node, parts); inConcat.add(node); }
  else parts.push({ v: true });
}
function tpl(node, parts) {
  node.quasis.forEach((q, i) => { parts.push({ s: q.value.cooked ?? q.value.raw }); if (i < node.expressions.length) parts.push({ v: true, e: node.expressions[i] }); });
}
function key(parts) { let n = 0, k = ''; for (const p of parts) k += p.v ? `{${n++}}` : p.s.replace(/\{(\d+)\}/g, '{ $1}'); return k; }
walk.full(ast, node => {
  if (node.type === 'BinaryExpression' && node.operator === '+') {
    const parts = []; flat(node, parts);
    if (parts.some(p => !p.v)) addMarkup(key(parts));
  }
});
walk.full(ast, node => {
  if (inConcat.has(node)) return;
  if (node.type === 'Literal' && typeof node.value === 'string') addMarkup(node.value);
  else if (node.type === 'TemplateLiteral') { const parts = []; tpl(node, parts); addMarkup(key(parts)); }
});
// textes à l'intérieur des expressions ternaires des gabarits : déjà vus comme littéraux
const list = [...out.keys()];
fs.writeFileSync(process.argv[3], JSON.stringify(list, null, 0));
console.log('clés', list.length, 'caractères', list.reduce((a, k) => a + k.length, 0), 'avec {n}', list.filter(k => /\{\d\}/.test(k)).length);
