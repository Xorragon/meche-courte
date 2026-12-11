// Bomzo : langue du jeu. Le jeu est écrit en français ; en anglais, chaque texte affiché passe par T() au moment où il s'affiche :
// texte et attributs de la page (MutationObserver), texte dessiné sur les canevas (fillText, strokeText, measureText), alert/confirm/prompt.
// Dictionnaire : lang-en.js (window.I18N_EN), chargé seulement en anglais. Les clés avec {0}, {1}… sont des gabarits ;
// les morceaux variables sont traduits à leur tour (pluriels, textes imbriqués). Les noms des persos ne sont pas traduits.
(function () {
  'use strict';
  var LANG = 'fr';
  try {
    var st = JSON.parse(localStorage.getItem('meche-courte') || 'null');
    LANG = st && (st.lang === 'en' || st.lang === 'fr') ? st.lang : (/^fr\b/i.test(navigator.language || '') ? 'fr' : 'en');
  } catch (e) {}
  if (/[?&]lang=(en|fr)\b/.test(location.search)) LANG = RegExp.$1;
  window.LANG = LANG;
  window.T = function (s) { return s; };
  if (LANG !== 'en') return;
  document.documentElement.lang = 'en';
  document.write('<script src="lang-en.js"><\/script>');   // dictionnaire, chargé avant la suite de la page
  var EX = null, PATS = null, cache = new Map(), SKIP = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1, INPUT: 1, NOSCRIPT: 1 };
  function init() {
    if (EX) return true;
    var D = window.I18N_EN; if (!D) return false;
    EX = new Map(); PATS = [];
    for (var k in D) {
      if (!/\{\d+\}/.test(k)) { EX.set(k, D[k]); continue; }
      var lit = k.replace(/\{\d+\}/g, '').length, ids = [];
      var re = '^' + k.replace(/[.*+?^$()|[\]\\]/g, '\\$&').replace(/\{(\d+)\}/g, function (_, n) { ids.push(+n); return '([\\s\\S]*?)'; }) + '$';
      PATS.push({ re: new RegExp(re), ids: ids, out: D[k], lit: lit });
    }
    PATS.sort(function (a, b) { return b.lit - a.lit; });   // les gabarits les plus précis d'abord
    return true;
  }
  var ORD = function (n) { n = +n; var s = n % 100 >= 11 && n % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th'; return n + s; };
  var SEPS = [' · ', ' — ', '\n', ' : ', ' | ', ', '];
  function tr(core) {
    var e = EX.get(core); if (e !== undefined) return e;
    var nm = core.replace(/\s+/g, ' ');   // texte de la page coupé sur plusieurs lignes dans le source
    if (nm !== core) { e = EX.get(nm); if (e !== undefined) return e; }
    var m = /^(\d+)(?:er|re|e|ème)$/.exec(core); if (m) return ORD(m[1]);
    m = /^([+−-]?[\d\s.,]+) ([^\d][\s\S]*)$/.exec(nm);   // « 25 niveaux gagnés », « 3 parties »
    if (m) { e = EX.get(m[2]); if (e !== undefined) return m[1] + ' ' + e; }
    for (var i = 0; i < PATS.length; i++) {
      var P = PATS[i], mm = P.re.exec(nm); if (!mm) continue;
      var vals = []; P.ids.forEach(function (id, j) { vals[id] = mm[j + 1]; });
      return P.out.replace(/\{(\d+)\}/g, function (_, n) { var v = vals[+n]; return v === undefined ? '' : T(v); });
    }
    // ponctuation autour : « : texte. », « (texte) »
    var pm = /^([:,·(«"\s]*)([\s\S]*?)([.!?…)»":,\s]*)$/.exec(nm);
    if (pm && (pm[1] || pm[3]) && pm[2].length > 1) { e = EX.get(pm[2]); if (e !== undefined) return pm[1].replace(' :', ':') + e + pm[3].replace(' !', '!').replace(' ?', '?').replace(' :', ':'); }
    for (var s = 0; s < SEPS.length; s++) {
      var sep = SEPS[s]; if (core.indexOf(sep) < 0) continue;
      var parts = core.split(sep), ch = false;
      var tp = parts.map(function (x, j) { var a = T(x); if (a !== x || !j) return a; var b = T(sep + x); return b !== sep + x && b.indexOf(sep.trim()) === 0 ? b.slice(sep.trim().length).trim() : a; });
      for (var j = 0; j < parts.length; j++) if (tp[j] !== parts[j]) ch = true;
      if (ch) return tp.join(sep === ' : ' ? ': ' : sep);
    }
    return null;
  }
  var depth = 0;
  function T(s) {
    if (typeof s !== 'string' || s.length < 2 || !init()) return s;
    var c = cache.get(s); if (c !== undefined) return c;
    if (depth > 6) return s;   // morceaux imbriqués : on s'arrête là
    var r = s, m = /^(\s*)([\s\S]*?)(\s*)$/.exec(s);
    depth++;
    try { if (/[A-Za-zÀ-ÿ]/.test(m[2])) { var t = tr(m[2]); if (t !== null) r = m[1] + t + m[3]; } } finally { depth--; }
    if (cache.size > 8000) cache.clear();
    cache.set(s, r); return r;
  }
  window.T = T;
  // ---- canevas
  var C2 = CanvasRenderingContext2D.prototype;
  ['fillText', 'strokeText', 'measureText'].forEach(function (f) {
    var o = C2[f];
    C2[f] = function (t) { if (typeof t === 'string' && t.length > 1) arguments[0] = T(t); return o.apply(this, arguments); };
  });
  ['alert', 'confirm', 'prompt'].forEach(function (f) { var o = window[f]; window[f] = function (t) { if (typeof t === 'string') arguments[0] = T(t); return o.apply(window, arguments); }; });
  // ---- page
  var ATTRS = ['title', 'placeholder', 'aria-label', 'alt', 'data-tip'];
  function skip(el) { for (; el; el = el.parentNode) { if (SKIP[el.nodeName] || (el.hasAttribute && el.hasAttribute('data-notr'))) return true; if (el.isContentEditable) return true; } return false; }
  function txt(n) { var v = n.nodeValue; if (!v || v.length < 2 || !/[A-Za-zÀ-ÿ]/.test(v) || skip(n.parentNode)) return; var t = T(v); if (t !== v) n.nodeValue = t; }
  function attrs(el) { for (var i = 0; i < ATTRS.length; i++) { var a = ATTRS[i], v = el.getAttribute(a); if (v && v.length > 1) { var t = T(v); if (t !== v) el.setAttribute(a, t); } } }
  function deep(n) {
    if (n.nodeType === 3) { txt(n); return; }
    if (n.nodeType !== 1) return;
    if (n.nodeName === 'INPUT' || n.nodeName === 'TEXTAREA') attrs(n);   // infobulle et texte d'exemple, jamais la valeur tapée
    if (SKIP[n.nodeName]) return;
    attrs(n);
    if (n.nodeName === 'INPUT' && (n.type === 'button' || n.type === 'submit') && n.value) { var t = T(n.value); if (t !== n.value) n.value = t; }
    for (var c = n.firstChild; c; c = c.nextSibling) deep(c);
  }
  var mo = new MutationObserver(function (list) {
    if (!init()) return;
    for (var i = 0; i < list.length; i++) {
      var r = list[i];
      if (r.type === 'childList') for (var j = 0; j < r.addedNodes.length; j++) deep(r.addedNodes[j]);
      else if (r.type === 'characterData') txt(r.target);
      else if (r.type === 'attributes') attrs(r.target);
    }
  });
  mo.observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS });
  document.addEventListener('DOMContentLoaded', function () { if (init()) deep(document.documentElement); });
})();
