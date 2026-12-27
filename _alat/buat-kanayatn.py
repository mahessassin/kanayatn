# Bangun ~/alih-aksara-kanayatn/index.html dari halaman Jawa (mengikuti buat-bima.py)
# Aksara Kanayatn (Orop Kanayatn) belum ada di Unicode: ditulis di Area Penggunaan Pribadi U+E100–U+E12F
# dan ditampilkan dengan font Adil Talino.
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def kn(*teks):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 600) for c in t) / 1000

(SALAM, JUDUL, TERIMA, SEMBOYAN, HURUF_A, KAPITAL_A, ANGKA_A, TANYA_A, GAMBAR_A) = kn(
    "Adil Ka' Talino", 'Aksara Kanayatn', 'Terima kasih', 'Talino', 'Huruf', 'Kapital', 'Angka', 'Tanya jawab', 'Gambar')
C_NG, C_KANAYATN, C_ABA, C_KA, C_NGABANG, C_JUBATA, C_2026, C_BASENGAT_PISAH = kn('ng', 'Kanayatn', 'Aba', "ka'", 'Ngabang', 'Jubata', '2026', 'Base^n^gat')
KA = '\uE11C'
LANG = 'knx'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Kanayatn (aksara Dayak Kanayatn) secara langsung, lengkap dengan huruf ng, huruf gabungan tn, huruf kapital a, b, c, angka, dan uraian tiap huruf. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Kanayatn · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Kanayatn Online: Latin ke Aksara Dayak Kanayatn dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Kanayatn: Latin ⇄ aksara Dayak Kanayatn')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/kanayatn')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/kanayatn'")
s = s.replace('aksara-jawa.png', 'aksara-kanayatn.png')
rep('content="#efe5d6" media', 'content="#e8efe6" media')
rep('content="#1e1712" media', 'content="#0f1712" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Kanayatn: tulisan aksara Kanayatn pada perisai talawang Dayak"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/AdilTalino-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Kanayatn (Orop Kanayatn), aksara alfabet untuk bahasa Dayak Kanayatn di Kalimantan Barat, dan sebaliknya. Aksara Kanayatn belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Adil Talino buatan sendiri. Ada huruf ng, huruf gabungan tn, huruf kapital a, b, c, angka Kanayatn, uraian tiap huruf, editor gambar, serta falsafah dan kata-kata Dayak Kanayatn. Tampilannya berwarna hijau rimba, dengan perisai talawang yang bertulis aksara Kanayatn dan bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Kanayatn';src:url('fonts/AdilTalino-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+E100-E12F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Kanayatn'")
s = s.replace('"Aksara Jawa"', '"Aksara Kanayatn"')

# Palet hijau rimba, kayu, dan merah perisai
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#e8efe6,#0f1712);--g1:light-dark(#a9c8ad,#2f5a3c);--g2:light-dark(#bfd6c1,#264a32);--g3:light-dark(#d3e3d4,#1d3826);--g4:light-dark(#e3ede3,#16291c);\n'
       ' --aksen:light-dark(#1e7046,#86d4a6);\n'
       ' --lempeng-garis:light-dark(#2a1d12,#f0dcc0);--lempeng-isi:light-dark(#e4c690,#4a3820);--kilau:light-dark(#ffffff,#f7ecd2);--bulan:light-dark(#f4f8f3,#18231b);--aksen-ink:light-dark(#ffffff,#07150c);\n'
       ' --kayu:light-dark(#8a5a2b,#7a5430);--tali:light-dark(#a3241c,#e07a6a);\n'
       ' --bg:light-dark(#f5f8f4,#0b120d);--card:light-dark(#ffffff,#121b15);--ink:light-dark(#16241b,#e6f0e9);\n'
       ' --soft:light-dark(#56685b,#a3b5a8);--line:light-dark(#dde7de,#25332a);--hover:light-dark(#edf4ee,#1a261e);\n'
       ' --aks:light-dark(#16241b,#eef5f0);')
for a, b in [('#3a2717', '#16241b'), ('%233a2717', '%2316241b'), ('#8b5a2b', '#1e7046'), ('#e0b787', '#86d4a6'),
             ('#6e4520', '#2a1d12'), ('#f8f1e6', '#f1f6f1')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "kayu: ['#ead7b4', '#cfae7a']")
rep("sogan: ['#5a3518', '#26140a']", "rimba: ['#2a7a4f', '#0e3320']")
s = s.replace("['#1e7046', 'soga']", "['#1e7046', 'hijau rimba']").replace("['#16241b', 'cokelat sogan']", "['#16241b', 'tinta gelap']")

# ---------------- Hero: perisai talawang bertulis aksara Kanayatn ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 720px}\n'
    '.lempeng-svg text{font-family:\'Aksara Kanayatn\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-18px;height:200px;width:auto;max-width:none}')

# Tulisan pada pita perisai, dari atas ke bawah. Ukuran huruf dihitung dari lebar glif agar pas di dalam perisai.
TEKS_PITA = ["Adil Ka' Talino", "Bacuramin Ka' Saruga", "Basengat Ka' Jubata", 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala']
BARIS = kn(*TEKS_PITA)
PITA_Y = [240, 318, 396, 474, 552]
PERISAI = 'M262,60 L396,172 L396,570 L262,706 L128,570 L128,172 Z'
LEBAR_PITA = 236
pita = ''.join(
    f'<path d="M136,{y-28} L388,{y-28}" stroke="var(--lempeng-garis)" stroke-width="1.6" opacity=".45"/>'
    f'<text x="262" y="{y+8}" text-anchor="middle" font-size="{min(32, LEBAR_PITA / lebar_em(BARIS[k])):.1f}">{BARIS[k]}</text>'
    for k, y in enumerate(PITA_Y))
def sulur(cx, cy, r, arah, putar):
    import math
    titik = []
    for i in range(0, 61):
        a = i / 60 * math.pi * 3 + putar; rr = r * (1 - i / 72)
        titik.append(f'{cx + arah * math.cos(a) * rr:.1f},{cy + math.sin(a) * rr:.1f}')
    return f'<polyline points="{" ".join(titik)}" fill="none" stroke="var(--tali)" stroke-width="3.2" stroke-linecap="round"/>'
hiasan = (sulur(232, 150, 20, 1, 0) + sulur(292, 150, 20, -1, 0) + sulur(232, 618, 20, 1, 3.14) + sulur(292, 618, 20, -1, 3.14))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{PERISAI}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="380" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,620 C360,606 410,634 470,620 S560,608 600,618"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Talawang: perisai kayu Dayak. Pita perisai bertulis aksara Kanayatn: falsafah "Adil Ka' Talino,
           Bacuramin Ka' Saruga, Basengat Ka' Jubata", nama pembuat "Mahesa Muhammad Elba",
           dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <path d="{PERISAI}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="3" stroke-linejoin="round"/>
        <path d="M262,80 L378,178 L378,562 L262,684 L146,562 L146,178 Z" fill="none" stroke="var(--lempeng-garis)" stroke-width="1.4" opacity=".55" stroke-linejoin="round"/>
        {hiasan}
        <g clip-path="url(#atap-klip)">{pita}
          <rect x="120" y="56" width="284" height="656" fill="url(#kilau)" opacity=".9"/>
        </g>
        <!-- Pegangan di belakang perisai -->
        <path d="M262,706 L262,732" stroke="var(--kayu)" stroke-width="10" stroke-linecap="round"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: perisai bergoyang dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik perisai: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 680;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Kanayatn';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../minang/" title="Alih aksara Minangkabau">Aksara Minangkabau</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Kanayatn</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#semboyan">Talino</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Adil Ka\' Talino</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Kanayatn</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#semboyan">Talino</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../minang/">Aksara Minangkabau</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Dayak Kanayatn dari Kalimantan Barat. Ketik dalam huruf Latin, aksara Kanayatn langsung muncul, huruf demi huruf. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi tulisannya hanya tampil dengan font Adil Talino buatan situs ini.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Aksara Kanayatn").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Kanayatn di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Adil Ka' Talino,
Bacuramin Ka' Saruga,
Basengat Ka' Jubata.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Kanayatn yang disalin dari situs ini. Huruf kapital hanya dikenali pada a, b, c; awal kalimat otomatis diberi huruf kapital. Tanda petik yang tadinya ditulis k terbaca k.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aksara Kanayatn adalah alfabet: satu huruf Latin, satu huruf Kanayatn. <b>ng</b> punya huruf sendiri <span class="aks">{C_NG}</span>, '
       f'dan <b>tn</b> ditulis dengan huruf gabungan: <b>Kanayatn</b> → <span class="aks">{C_KANAYATN}</span>. '
       f'Huruf kapital <b>A, B, C</b> digambar dengan garis yang menembus lingkaran: <b>Aba</b> → <span class="aks">{C_ABA}</span>; huruf lain sama saja kapital atau tidak. '
       f'Tanda petik sesudah huruf ditulis k: <b>ka\'</b> → <span class="aks">{C_KA}</span>. Ketik <b>^</b> untuk memisahkan, misalnya <b>n^g</b> untuk n dan g. '
       f'Angka memakai angka Kanayatn, tanda baca tetap.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Kanayatn</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Kanayatn di aplikasi lain?</b> Aksara Kanayatn belum ada di Unicode, jadi teks yang disalin hanya tampil bila font Adil Talino terpasang; tanpa font itu tampil kotak-kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/AdilTalino-Regular.ttf" download>Unduh font Adil Talino</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Kanayatn',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, HURUF, KAPITAL, ANGKA } = window.AksaraKanayatn;")
s = s.replace("'aksj-'", "'akskn-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Kanayatn')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Kanayatn';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Kanayatn' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'knx' : 'knx-Latn';\n    latin.lang = a === 'maju' ? 'knx-Latn' : 'knx';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Kanayatn', 'Pontianak', 'Landak', 'Ngabang', 'Mempawah', 'Bengkayang', 'Jubata', 'Radakng', 'Naik Dango', 'Binua'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const ABJAD = [...'abcdefghijklmnopqrstuvwxyz', 'ng', 'tn'];
  const KET = { ng: 'huruf sendiri', tn: 'huruf gabungan', a: 'kecil', b: 'kecil', c: 'kecil' };
  $('g-wyanjana').innerHTML = ABJAD.map(l => tile(HURUF[l], l, KET[l] || '')).join('');
  $('g-ngimbang').innerHTML = ['A', 'B', 'C'].map(l => tile(KAPITAL[l], l, 'kapital')).join('');
  $('g-sandhangan').innerHTML = Object.keys(ANGKA).map(n => tile(ANGKA[n], n, '')).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Teks tampil sebagai aksara Kanayatn hanya bila font Adil Talino terpasang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Kanayatn (pengganti paribasan) ----------------
SEMBOYAN_DATA = [
    {'l': "Adil Ka' Talino, Bacuramin Ka' Saruga, Basengat Ka' Jubata",
     'a': 'Adil kepada sesama manusia, bercermin ke surga, dan hidup karena napas dari Tuhan. Falsafah hidup orang Dayak Kanayatn, sering diucapkan sebagai salam dalam acara adat.',
     's': 'Falsafah hidup'},
    {'l': 'Naik Dango', 'a': 'Upacara syukur atas panen padi. Padi hasil panen dinaikkan ke dango, lumbung padi, sambil berdoa kepada Jubata agar panen berikutnya melimpah.',
     's': 'Upacara adat'},
    {'l': 'Radakng', 'a': 'Rumah panjang Dayak Kanayatn yang berdiri di atas tiang dan dihuni banyak keluarga. Rumah Radakng di Pontianak dibangun sebagai tiruannya.',
     's': 'Rumah adat'},
    {'l': 'Jubata', 'a': 'Sebutan Tuhan dalam kepercayaan Dayak Kanayatn, tempat manusia memohon berkat dan keselamatan.',
     's': 'Kepercayaan'},
    {'l': 'Nyangahatn', 'a': 'Doa adat yang diucapkan pemuka adat (panyangahatn) untuk membuka upacara, memohon kepada Jubata.',
     's': 'Doa adat'},
    {'l': 'Binua', 'a': 'Wilayah adat Dayak Kanayatn, gabungan beberapa kampung yang dipimpin seorang timanggong.',
     's': 'Wilayah adat'},
]
for k in SEMBOYAN_DATA:
    k['x'] = kn(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="knx-Latn">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(SEMBOYAN_DATA))
SEMBOYAN_HTML = f'''<section class="kt" id="semboyan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Dayak Kanayatn</p>
    <h2>Kata-kata Kanayatn</h2>
    <p class="isi">Falsafah hidup, upacara, rumah adat, dan kepercayaan Dayak Kanayatn, ditulis dalam aksara Kanayatn. Klik <b>Tulis di alat</b> untuk melihat uraian tiap hurufnya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', SEMBOYAN_HTML)

SEMBOYAN_CSS = '''
/* Kata-kata Kanayatn */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', SEMBOYAN_CSS + '\n/* Arah & uraian */')

SEMBOYAN_JS = '''<script>
{
  // Kata-kata Kanayatn: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in SEMBOYAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', SEMBOYAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan angka aksara Kanayatn</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf mengikuti tabel aksara Kanayatn di Wikimedia Commons, digambar ulang dengan goresan bulat. Kodenya di Area Penggunaan Pribadi Unicode, karena aksara Kanayatn belum ada di Unicode.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>26 huruf a–z, ditambah huruf ng dan huruf gabungan tn</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf kapital <span class="aks" aria-hidden="true">{KAPITAL_A}</span><small>hanya a, b, c yang punya bentuk kapital</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Angka <span class="aks" aria-hidden="true">{ANGKA_A}</span><small>angka 0–9</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: <a href="https://id.wikipedia.org/wiki/Aksara_Kanayatn">Aksara Kanayatn</a> (Wikipedia bahasa Indonesia); tabel huruf dan contoh kalimat di Wikimedia Commons '
               '(<a href="https://commons.wikimedia.org/wiki/File:Aksara_Kanayatn-01.jpg">Aksara Kanayatn-01.jpg</a>, <a href="https://commons.wikimedia.org/wiki/File:Aksara_Kanayatn-02.png">Aksara Kanayatn-02.png</a>).')
FAQ = [
    ('Apa itu aksara Kanayatn?',
     'Aksara Kanayatn atau Orop Kanayatn adalah aksara rekaan untuk menulis bahasa Kanayatn, bahasa orang Dayak Kanayatn di Kabupaten Landak, Mempawah, Kubu Raya, Bengkayang, dan sekitar Pontianak, Kalimantan Barat. Aksara ini dirumuskan dalam Lokakarya Merumuskan Abjad Dayak Kanayatn oleh Institut Kajian Budaya Kalimantan Barat bersama Yayasan Kartidaya, untuk menjaga bahasa Kanayatn yang mulai terdesak bahasa lain. Berbeda dengan kebanyakan aksara Nusantara yang berasal dari aksara Brahmi, aksara Kanayatn adalah alfabet: setiap bunyi ditulis dengan satu huruf. Pemakaiannya masih terbatas.',
     'Aksara Kanayatn atau <b>Orop Kanayatn</b> adalah aksara rekaan untuk menulis bahasa Kanayatn, bahasa orang Dayak Kanayatn di Kabupaten Landak, Mempawah, Kubu Raya, Bengkayang, dan sekitar Pontianak, Kalimantan Barat. Aksara ini dirumuskan dalam <i>Lokakarya Merumuskan Abjad Dayak Kanayatn</i> oleh Institut Kajian Budaya Kalimantan Barat bersama Yayasan Kartidaya, untuk menjaga bahasa Kanayatn yang mulai terdesak bahasa lain. Berbeda dengan kebanyakan aksara Nusantara yang berasal dari aksara Brahmi, aksara Kanayatn adalah <b>alfabet</b>: setiap bunyi ditulis dengan satu huruf. Pemakaiannya masih terbatas.'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Aksara Kanayatn belum ada di Unicode, standar huruf komputer, dan sejauh yang kami ketahui belum pernah diusulkan. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) U+E100–U+E12F dan hanya tampil dengan font Adil Talino buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Aksara Kanayatn belum ada di <b>Unicode</b>, standar huruf komputer, dan sejauh yang kami ketahui belum pernah diusulkan. Hurufnya ditaruh di Area Penggunaan Pribadi (<i>Private Use Area</i>) U+E100–U+E12F dan hanya tampil dengan font <b>Adil Talino</b> buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/AdilTalino-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Kanayatn?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Kanayatn langsung muncul di sebelahnya. Sorot atau sentuh huruf untuk melihat uraiannya, misalnya tn di akhir kata Kanayatn ditulis dengan satu huruf gabungan. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Kanayatn langsung muncul di sebelahnya. Sorot atau sentuh huruf untuk melihat uraiannya, misalnya <i>tn</i> di akhir kata <i>Kanayatn</i> {A_(C_KANAYATN)} ditulis dengan satu huruf gabungan. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Apa yang khas dari huruf Kanayatn?',
     'Bentuk hurufnya sederhana, dari garis lurus, lengkung, dan lingkaran. Bunyi ng punya huruf sendiri, misalnya Ngabang, dan tn, bunyi akhir yang sering muncul dalam bahasa Kanayatn, ditulis dengan huruf gabungan. Hanya huruf a, b, dan c yang punya bentuk kapital: lingkarannya ditembus garis tegak, sedangkan bentuk kecilnya lingkaran berongga, misalnya Aba. Dalam contoh kalimat resmi, tanda petik pada ka\' ditulis dengan huruf k, dan ng pada basengat ditulis dengan n dan g terpisah; ketik n^g bila ingin menulis seperti itu.',
     f'Bentuk hurufnya sederhana, dari garis lurus, lengkung, dan lingkaran. Bunyi <b>ng</b> punya huruf sendiri: <i>Ngabang</i> {A_(C_NGABANG)}, dan <b>tn</b>, bunyi akhir yang sering muncul dalam bahasa Kanayatn, ditulis dengan huruf gabungan. Hanya huruf <b>a, b, c</b> yang punya bentuk kapital: lingkarannya ditembus garis tegak, sedangkan bentuk kecilnya lingkaran berongga: <i>Aba</i> {A_(C_ABA)}. Dalam contoh kalimat resmi, tanda petik pada <i>ka\'</i> ditulis dengan huruf k {A_(C_KA)}, dan <i>ng</i> pada <i>basengat</i> ditulis dengan n dan g terpisah {A_(C_BASENGAT_PISAH)}; ketik <b>n^g</b> bila ingin menulis seperti itu.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Adil Talino digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengikuti tabel huruf dan contoh kalimat aksara Kanayatn di Wikimedia Commons. Nama font diambil dari falsafah Dayak Kanayatn, Adil Ka\' Talino. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Adil Talino</b> digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengikuti tabel huruf dan contoh kalimat aksara Kanayatn di Wikimedia Commons. Nama font diambil dari falsafah Dayak Kanayatn, <i>Adil Ka\' Talino</i>. Font ini berlisensi SIL Open Font License 1.1.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah aksara Kanayatn punya angka dan tanda baca?',
     'Aksara Kanayatn punya angka sendiri dari 0 sampai 9, dan alat ini memakainya, misalnya 2026. Tabelnya tidak memuat tanda baca, dan dalam contoh kalimat resmi koma tidak ditulis. Di situs ini tanda baca Latin dibiarkan apa adanya.',
     f'Aksara Kanayatn punya <b>angka sendiri</b> dari 0 sampai 9, dan alat ini memakainya: <i>2026</i> {A_(C_2026)}. Tabelnya tidak memuat tanda baca, dan dalam contoh kalimat resmi koma tidak ditulis. Di situs ini tanda baca Latin dibiarkan apa adanya.'),
    ('Apakah alih aksara Kanayatn ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Kanayatn ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, dan Bima, serta font Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, dan Adil Talino.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, dan <a href="../bima/">Bima</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Kanayatn</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/kanayatn/'; node['image'] = 'https://aksara.terus.in/kanayatn/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/kanayatn/#aplikasi'; node['name'] = 'Alih Aksara Kanayatn'
        node['url'] = 'https://aksara.terus.in/kanayatn/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/kanayatn/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Kanayatn', 'Alih aksara aksara Kanayatn ke Latin', 'Huruf ng dan huruf gabungan tn',
                               'Huruf kapital a, b, c dan angka Kanayatn', 'Uraian tiap huruf', 'Editor gambar aksara Kanayatn', 'Kata-kata Dayak Kanayatn', 'Font Adil Talino']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/kanayatn/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Kanayatn di halaman ini ditampilkan dengan font <a href="fonts/AdilTalino-Regular.ttf" download>Adil Talino</a> (SIL Open Font License 1.1) di Area Penggunaan Pribadi Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../minang/">Minangkabau</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../bima/">Bima</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Adil Talino © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Dayak%20Kanayatn')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fkanayatn%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraKanayatn')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Aksara Kanayatn belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram tampil kotak-kotak. Agar tetap berbentuk aksara Kanayatn,')
rep('Agar tetap berbentuk aksara Kanayatn, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Kanayatn, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraKanayatn.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Kanayatn', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Naik Dango',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Adil Ka\\' Talino', jenis: 'dua', ukuran: 80, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join('\\u%04X' % c for c in range(0xE100, 0xE11F)) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Kanayatn di aksara.terus.in/kanayatn';")
rep("document.fonts.load('400 100px \"Aksara Kanayatn\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Kanayatn\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Kanayatn\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Kanayatn\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Kanayatn').replace('alih aksara Jawa ini', 'alih aksara Kanayatn ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/kanayatn')
s = s.replace('aksara Jawa', 'aksara Kanayatn').replace('Aksara Jawa', 'Aksara Kanayatn')
s = s.replace('aksara <a href="../jawa/">Kanayatn</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor (tulisan selalu berspasi, jadi aturan suku kata tidak terpakai)
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE11B/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian semboyan */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'kanayatn', '#16241b')
rep('.lead{', '.lead a{color:var(--aksen)}\n#tik-e{display:none!important}\n.lead{')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
