/*!
 * Alih aksara Kanayatn: mesin alih aksara Latin ⇄ aksara Kanayatn (Orop Kanayatn)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/kanayatn
 */
// Aksara Kanayatn adalah aksara alfabet rekaan untuk bahasa Dayak Kanayatn (Kalimantan Barat), dirumuskan dalam
// lokakarya Institut Dayakologi (Institut Kajian Budaya Kalimantan Barat) bersama Yayasan Kartidaya. Satu huruf Latin
// = satu huruf Kanayatn; ada huruf khusus ng dan huruf gabungan tn, serta angka sendiri. Huruf a, b, c punya bentuk
// kapital (garis tegak menembus lingkaran) dan bentuk kecil (lingkaran berongga); huruf lain tidak membedakan kapital.
// Aksara ini BELUM ada di Unicode: hurufnya ditaruh di Area Penggunaan Pribadi U+E100–U+E12F dan hanya tampil
// dengan font Adil Talino. Tanda baca tetap tanda baca Latin. Ketik ^ untuk memisahkan, misalnya n^g = n + g.
// Tanda petik sesudah huruf (bunyi hentian, misalnya ka') ditulis dengan huruf k, seperti contoh resmi "Adil kak talino".
(function (root) {
  const HURUF = {};
  'abcdefghijklmnopqrstuvwxyz'.split('').forEach((l, i) => { HURUF[l] = String.fromCharCode(0xE100 + i); });
  HURUF.ng = '\uE11A'; HURUF.tn = '\uE11B';
  const KAPITAL = { A: '\uE11C', B: '\uE11D', C: '\uE11E' };
  const ANGKA = {};
  for (let i = 0; i < 10; i++) ANGKA[i] = String.fromCharCode(0xE120 + i);

  const TOKEN = /\^|ng|tn|[a-z]|[0-9]|[\s\S]/gi;

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/[ŋŊ]/g, m => m === 'Ŋ' ? 'Ng' : 'ng').replace(/[ɲƝ]/g, m => m === 'Ɲ' ? 'Ny' : 'ny')
      .replace(/[éèêēëĕə]/g, 'e').replace(/[ÉÈÊĒË]/g, 'E')
      .replace(/[ôōòó]/g, 'o').replace(/[ÔŌÒÓ]/g, 'O').replace(/[āàâá]/g, 'a').replace(/[ĀÀÂÁ]/g, 'A')
      .replace(/[īìîí]/g, 'i').replace(/[ĪÌÎÍ]/g, 'I').replace(/[ūùûú]/g, 'u').replace(/[ŪÙÛÚ]/g, 'U')
      .replace(/ћ/g, 'tn').replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Memecah teks menjadi huruf: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisis(teks, { spasi = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' '));
    const seg = [];
    for (let i = 0; i < t.length; i++) {
      const x = t[i];
      if (x === '^') continue;
      const kecil = x.toLowerCase();
      if (x === "'" && /^[a-z]+$/i.test(t[i - 1] || '')) { seg.push({ a: HURUF.k, l: x, k: "tanda ' (hentian) ditulis huruf k" }); continue; }
      if (x in KAPITAL) seg.push({ a: KAPITAL[x], l: x, k: `huruf ${x} kapital (garis menembus lingkaran)` });
      else if (kecil === 'ng') seg.push({ a: HURUF.ng, l: x, k: 'huruf ng' });
      else if (kecil === 'tn') seg.push({ a: HURUF.tn, l: x, k: 'huruf gabungan tn' });
      else if (kecil in HURUF) seg.push({ a: HURUF[kecil], l: x, k: /[abc]/.test(x) ? `huruf ${x} kecil (lingkaran berongga)` : `huruf ${kecil}` });
      else if (x in ANGKA) seg.push({ a: ANGKA[x], l: x, k: `angka ${x}` });
      else seg.push({ a: x, l: x, k: '' });
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin. Kapital hanya dikenali pada a, b, c; awal kalimat diberi huruf kapital.
  const BALIK = {};
  for (const [l, a] of Object.entries(HURUF)) BALIK[a] = l;
  for (const [l, a] of Object.entries(KAPITAL)) BALIK[a] = l;
  for (const [l, a] of Object.entries(ANGKA)) BALIK[a] = l;
  function balik(teks) {
    const out = [...String(teks).normalize('NFC')].map(c => BALIK[c] ?? c).join('');
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Kanayatn',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/kanayatn',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraKanayatn = { alihAksara, analisis, balik, siapkan, latinRapi, HURUF, KAPITAL, ANGKA, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraKanayatn;
})(typeof window !== 'undefined' ? window : globalThis);
