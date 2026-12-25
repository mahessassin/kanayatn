# Bangun ~/alih-aksara-kanayatn/dokumen/index.html dari halaman Dokumen Kawi
# Aksara Kanayatn ditulis di Area Penggunaan Pribadi U+E100–U+E12F dan ditampilkan dengan font Adil Talino
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Kanayatn: Tulis dalam Latin, Jadi Aksara Dayak Kanayatn, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Kanayatn (aksara Dayak Kanayatn) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan huruf ng, huruf gabungan tn, dan angka Kanayatn. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#e8efe6" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#0f1712" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/AdilTalino-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Kanayatn';src:url('../fonts/AdilTalino-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+E100-E12F}")
# Palet hijau rimba dari halaman alih aksara Kanayatn
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#e8efe6,#0f1712);--g1:light-dark(#a9c8ad,#2f5a3c);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#1e7046,#86d4a6);--aksen-ink:light-dark(#ffffff,#07150c);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f5f8f4,#0b120d);--card:light-dark(#ffffff,#121b15);--ink:light-dark(#16241b,#e6f0e9);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#56685b,#a3b5a8);--line:light-dark(#dde7de,#25332a);--hover:light-dark(#edf4ee,#1a261e);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#16241b,#eef5f0);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e3ece4,#070d09);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#16241b').replace('#c98a66', '#5aa47a').replace('#d9bba8', '#b9d6c2').replace('#f6ede6', '#edf4ee').replace('#55443a', '#3e5446')
# Glif Adil Talino pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\uE11C</span><h1>Dokumen aksara Kanayatn</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
rep('<div class="seg seg-mati" role="group" aria-label="Spasi antarkata">', '<div class="seg seg-mati" role="group" aria-label="Spasi antarkata" style="display:none">')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan tanda"><button type="button" data-h="^" title="Pemisah, misalnya n^g untuk n dan g" aria-label="Sisipkan pemisah">^</button>'
       '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>ng</b> dan <b>tn</b> punya huruf sendiri; ketik <b>n^g</b> untuk n dan g terpisah. Tanda petik sesudah huruf ditulis k. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Naik Dango"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Kanayatn di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Aksara Kanayatn adalah alfabet: satu huruf Latin menjadi satu huruf Kanayatn: <i>Radakng</i> → <span class="aks" data-aks="Radakng"></span>.</li>
      <li><b>ng</b> punya huruf sendiri dan <b>tn</b> ditulis dengan huruf gabungan: <i>Kanayatn</i> → <span class="aks" data-aks="Kanayatn"></span>. Ketik <i>n^g</i> untuk n dan g terpisah.</li>
      <li>Huruf kapital <b>A, B, C</b> punya bentuk sendiri: <i>Binua</i> → <span class="aks" data-aks="Binua"></span>. Tanda petik sesudah huruf ditulis k: <i>ka'</i> → <span class="aks" data-aks="ka'"></span>. Angka ditulis dengan angka Kanayatn: 2026 → <span class="aks" data-aks="2026"></span>. Tanda baca tetap.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Area Penggunaan Pribadi, karena aksara Kanayatn belum ada di Unicode. Di Word, pasang font <a href="../fonts/AdilTalino-Regular.ttf" download>Adil Talino</a> agar tampil sebagai aksara Kanayatn; dengan font lain, teksnya tampil sebagai kotak. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya otomatis ditulis dengan angka Kanayatn, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraKanayatn;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // di antara huruf Kanayatn (Area Penggunaan Pribadi)
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Co})/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Adil Ka\\' Talino' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bacuramin Ka\\' Saruga, Basengat Ka\\' Jubata.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kanayatn. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 2026.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Adil Talino agar tampil sebagai aksara Kanayatn.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraKanayatn;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'knx';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Kanayatn'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Kanayatn').replace('angka Kawi', 'angka Kanayatn')
s = s.replace('Alih aksara Kawi', 'Alih aksara Kanayatn').replace('aksara Kawi', 'aksara Kanayatn').replace('Aksara Kawi', 'Aksara Kanayatn')
s = s.replace('/kawi/', '/kanayatn/').replace('aksara-kawi', 'aksara-kanayatn').replace('dokumen-kawi', 'dokumen-kanayatn')
s = s.replace('kaw-Kawi', 'knx').replace('kaw-Latn', 'knx-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "knx"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
