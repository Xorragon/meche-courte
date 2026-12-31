// Depuis la racine : node outils/couleurs/test.js (Node 18+, sans dépendance).
// Vérifie les fichiers et le cadrage après réparation. Ne nécessite ni serveur ni compte.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '../..');
const source = fs.readFileSync(path.join(root, 'jeu.html'), 'utf8');
const from = source.indexOf('const CHARS = [');
const to = source.indexOf('const charImg = ', from);
assert.ok(from > 0 && to > from);
const copies = [];
const context = { document: { createElement: () => ({
  getContext: () => ({
    drawImage(...args) { copies.push(args); },
    clearRect() {}, save() {}, restore() {}, scale() {}, translate() {}
  })
}) } };
const { CHARS, CHAR_VARS, CHAR_RECTS, TINT_ZONES, automaticCostumes, costumeAuto, teindre, prepareCharSheet, validVar, playerVar, materialMask, specialMask, applyFabric } =
  vm.runInNewContext(source.slice(from, to) +
    '\n({CHARS, CHAR_VARS, CHAR_RECTS, TINT_ZONES, automaticCostumes, costumeAuto, teindre, prepareCharSheet, validVar, playerVar, materialMask, specialMask, applyFabric})', context);

function sheet(name) {
  const src = path.join(root, 'assets', name + '.png');
  const bytes = fs.readFileSync(src);
  assert.equal(bytes.toString('ascii', 1, 4), 'PNG', src);
  const width = bytes.readUInt32BE(16), height = bytes.readUInt32BE(20);
  return { src, width, height, naturalWidth: width, naturalHeight: height };
}

let costumes = 0, frames = 0;
for (const [i, ch] of CHARS.entries()) {
  if (ch.gone) continue;
  const key = ch.key, list = CHAR_VARS[key];
  assert.ok(list && list.length > 1, key);
  assert.equal(new Set(list.map(([name]) => name)).size, list.length, key);
  for (const v of [undefined, null, -1, .5, '2', list.length, 99]) assert.equal(validVar(key, v), 0);
  for (const [v, [, swatch]] of list.entries()) {
    assert.match(swatch, /^#[a-f0-9]{6}$/i);
    assert.equal(playerVar({ skin: i, cs: { 7: v } }), v);
    costumes++;
    if (ch.sheet != null) {
      assert.ok(TINT_ZONES[key] || automaticCostumes.has(key));
      const im = sheet(key === 'brasimir' ? 'boss-demon' : 'npc-' + key);
      assert.ok(im.width >= 224 * 6 && im.height >= 224 * 4);
      continue;
    }
    const base = sheet('perso-' + key + (v && !automaticCostumes.has(key) && !TINT_ZONES[key] ? '-' + v : ''));
    copies.length = 0;
    const im = prepareCharSheet(key, base);
    for (const [pose, seq] of Object.entries(CHAR_RECTS[key])) {
      for (const [x, y, w, h] of seq) {
        const label = key + '-' + v + ' ' + pose;
        assert.ok(x >= 0 && y >= 0 && x+w <= im.width && y+h <= im.height, label);
        if (x+w > base.width) assert.ok(copies.length >= 3, label);
        frames++;
      }
    }
  }
}
console.log(CHAR_VARS && Object.keys(CHAR_VARS).length, 'persos,', costumes, 'tenues,', frames, 'cadrages vérifiés.');

// Les mêmes rouges et bleus peuvent appartenir à deux éléments différents.
// Limiter la sélection aux pièces visées, avant le choix de la nouvelle couleur.
const red = (key, face, x,y) => materialMask(key,face,x,y,353,162,207,207,45,64);
const blue = (key, face, x,y) => materialMask(key,face,x,y,217,103,210,107,149,210);
assert.ok(red('chevalier','up',.5,.69) > .9, 'cape');
assert.ok(red('chevalier','down',.5,.11) > .9, 'plumet');
assert.equal(blue('chevalier','up',.5,.48),0,'métal du heaume');
assert.ok(blue('mage','big',.1,.22) > .9, 'orbe');
assert.ok(red('gamin','big',.71,.93) > .9, 'baskets');
assert.equal(red('gamin','down',.5,.38),0,'visage de Gamino');
assert.equal(red('ours','down',.5,.24),0,'gueule de Grizzo');
assert.equal(blue('robot','big',.5,.42),0,'visière');
assert.ok(blue('robot','big',.5,.68) > .9,'combinaison');
const scarf = (x,y) => specialMask('mime',x,y,1344,896,355,150,207,207,57,69);
assert.equal(scarf(112,115),0,'sourire de Mimo');
assert.ok(scarf(112,136) > .9,'foulard de Mimo');
const sample = new Uint8ClampedArray([205,34,65,173, 121,20,36,255, 205,34,65,128]);
const original = sample.slice();
applyFabric(sample,new Uint8Array([255,255,0]),'chevalier',2);
assert.ok(sample[1] > sample[0] && sample[1] > sample[2], 'vert');
assert.ok(sample[1] > sample[5],'contraste des plis');
assert.equal(sample[3],173,'alpha');
assert.deepEqual(sample.slice(8),original.slice(8),'zone préservée');
console.log('Zones de teinte, détails protégés et transparence vérifiés.');

// Nouveau personnage sans variantes peintes, avec une case bombe de même couleur.
const sim = source.slice(from,to).replace('const CHARS = [',"const CHARS = [{key:'testAuto'},");
const testAuto = vm.runInNewContext(sim+"\nCHAR_VARS.testAuto", {});
assert.equal(testAuto.length,7);
const fixture = new Uint8ClampedArray([
  221,20,45,255, 181,8,36,255, 212,15,29,255, 219,157,111,255,
  211,13,41,255, 12,9,9,255, 250,245,242,255, 212,14,29,0
]);
const auto = costumeAuto(fixture,4,2,[2,0,1,1]);
assert.deepEqual([...auto],[255,255,0,0,255,0,0,0]);
const rgba=new Uint8ClampedArray(fixture.length);
auto.forEach((v,i)=>rgba[i*4+3]=v);
const variants=new Set();
for(const [,hex] of testAuto.slice(1)){
  const out=teindre(fixture,rgba,hex);
  variants.add(out.join(','));
  for(let p=0;p<8;p++){
    assert.equal(out[4*p+3],fixture[4*p+3]);
    if(!auto[p])assert.deepEqual([...out.slice(p*4,p*4+4)],[...fixture.slice(p*4,p*4+4)]);
  }
}
assert.equal(variants.size,6);
assert.ok(!costumeAuto(new Uint8Array(80).fill(190),5,4).some(Boolean));
console.log('Nouveau personnage, six variantes, bombe et zones protégées vérifiés.');

// Régressions observées sur les petites et les grandes poses du catalogue.
const greenBubble = materialMask('slime','big',.08,.8,97,154,230,130,230,76);
assert.equal(greenBubble,1,'goutte détachée de Gloop');
assert.equal(materialMask('slime','down',.50,.61,343,144,225,225,81,122),0,'bouche de Gloop');
assert.equal(blue('matou','big',.52,.38),0,'yeux de Matoun');
assert.ok(blue('matou','up',.51,.17)>.9,'chapeau de Matoun');
assert.equal(blue('ondine','big',.42,.38),0,'iris de Maréva');
assert.ok(blue('ondine','up',.42,.38)>.9,'cheveux de dos');
assert.equal(materialMask('cowboy','big',.5,.14,21,118,159,159,82,41),0,'étoile du chapeau');
assert.equal(red('mineur','down',.5,.36),0,'reflet des lunettes');
assert.ok(red('prospecteur','right',.52,.58)>.9,'manche visible de profil');
assert.equal(materialMask('sorciere','big',.412,.46,277,116,191,146,75,191),0,'iris');
assert.ok(materialMask('sorciere','right',.89,.43,297,116,191,185,75,191)>.9,'orbe de profil');
console.log('Détails de costumes et accessoires vérifiés.');

const api=vm.runInNewContext(source.slice(from,to)+'\n({freeCode,freePack,freeParts,freeTint,freeLayerMap,costumeFiles,CHARS})',{});
const v=api.freePack(['#E6404A',null,'#020202','#ffdd99']);
assert.equal(v,'pe6404a------020202ffdd99');
assert.equal(api.freePack(api.freeParts(v)),v);
assert.equal(api.freePack([null,null,null,null]),0);
for(const bad of [v+'0',v.slice(0,-1),'p------------------------','pzzzzzz------------------',null,{}])assert.equal(api.freeCode(bad),false);
const clean=vm.runInNewContext(source.slice(source.indexOf('const cosIdx ='),source.indexOf('// [bombe, flammes'))+'\ncosClean',{
  freeCode:api.freeCode, BOMB_SKINS:[],FLAME_SKINS:[],CARD_STYLES:[],CARD_PHRASES:[],ACH:[],MEGA_FX:[],PRES_MAX:5,clamp:(x,a,b)=>Math.max(a,Math.min(b,x))
});
for(const [skin,ch] of CHARS.entries())if(!ch.gone){
  const cs=clean(JSON.parse(JSON.stringify([0,0,0,0,0,0,0,v])));
  assert.equal(playerVar({skin,cs}),v);
  assert.equal(validVar(ch.key,'pinvalid'),0);
}
const base={},data=new Uint8ClampedArray(24).fill(136);
api.CHARS.push({key:'sample',mask:'rgb'});
api.costumeFiles.set(base,new Uint8ClampedArray([255,0,0,255,0,255,0,255,0,0,255,255,255,255,255,255,0,0,0,255,255,0,0,0]));
const layout=api.freeLayerMap(base,'sample',data,6,1);
assert.deepEqual([...layout.m],[1,2,3,4,0,0]);
const result=api.freeTint(data,layout,v);
assert.deepEqual([...result],[230,64,74,136,136,136,136,136,2,2,2,136,255,221,153,136,136,136,136,136,136,136,136,136]);
console.log('Palettes libres, format réseau et masques RGB vérifiés.');

const parts=vm.runInNewContext(source.slice(from,to)+'\n({looksHD,freePack,freeCode})',{});
const code6=parts.freePack(['#fff000',null,'#aa77cc',null],'q');
assert.equal(clean([0,0,0,0,0,0,0,code6])[7],code6);
assert.equal(parts.freeCode('q------------------------'),false);
for(const ch of CHARS.filter(c=>!c.gone&&c.key!=='rodeur')){
 const [labels,colours,quick]=parts.looksHD[ch.key];
 assert.equal(new Set(labels.split('|')).size,4,ch.key);
 assert.match(colours,/^[a-f0-9]{6}( [a-f0-9]{6}){3}$/);
 assert.match(quick,/^[1-4]+$/);
 assert.equal(validVar(ch.key,code6),code6);
 const file=fs.readFileSync(path.join(root,'assets','hd-'+ch.key+'.webp'));
 assert.equal(file.toString('ascii',8,12),'WEBP');
 assert.ok(file.length>5000,ch.key);
}
console.log('Portraits HD et quatre zones par personnage vérifiés.');
