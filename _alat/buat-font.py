# Membuat font "Adil Talino" untuk aksara Kanayatn (Orop Kanayatn), aksara Dayak Kanayatn dari Kalimantan Barat.
# Aksara ini belum ada di Unicode. Huruf disimpan di Private Use Area U+E100–U+E12F (tidak bertabrakan dengan
# font Tambo Alam di U+E000–U+E01F). Bentuknya digambar ulang dengan goresan bulat dari tabel huruf aksara Kanayatn
# di Wikimedia Commons (Berkas:Aksara Kanayatn-01.jpg). Huruf a, b, c punya bentuk kapital (garis tegak menembus
# lingkaran) dan bentuk kecil (lingkaran berongga).
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 70
T, B = 560, 0          # tinggi huruf dan garis dasar
SISI = 70              # jarak sisi kiri dan kanan

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'AdilTalino-Regular', 'Adil Talino', 'Adil Talino Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 900, 300
f.os2_winascent, f.os2_windescent = 960, 320
f.hhea_ascent, f.hhea_descent = 960, -320
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 900, -300, 0

def O(cx, cy, r):
    k = r * 0.5523
    return [(cx, cy + r), ('c', cx + k, cy + r, cx + r, cy + k, cx + r, cy), ('c', cx + r, cy - k, cx + k, cy - r, cx, cy - r),
            ('c', cx - k, cy - r, cx - r, cy - k, cx - r, cy), ('c', cx - r, cy + k, cx - k, cy + r, cx, cy + r)]

def busur(x1, x2, y, bawah):
    """Setengah lingkaran dari (x1,y) ke (x2,y), melengkung ke bawah atau ke atas."""
    r = (x2 - x1) / 2; m = x1 + r; k = r * 0.5523; d = -1 if bawah else 1
    return [('c', x1, y + d * k, m - k, y + d * r, m, y + d * r), ('c', m + k, y + d * r, x2, y + d * k, x2, y)]

def gelombang(tiang, mulai_atas, atas=T, bawah=B):
    """Garis tegak bersambung busur: U, ∩, dan huruf s, t, tn."""
    r = (tiang[1] - tiang[0]) / 2
    y = atas if mulai_atas else bawah
    jalur = [(tiang[0], y)]
    bawah_dulu = mulai_atas
    for i in range(len(tiang) - 1):
        yb = bawah + r if bawah_dulu else atas - r
        jalur.append((tiang[i], yb))
        jalur += busur(tiang[i], tiang[i + 1], yb, bawah_dulu)
        bawah_dulu = not bawah_dulu
    jalur.append((tiang[-1], atas if not bawah_dulu else bawah))
    return jalur

HURUF = {
    # nama: (kode, goresan)
    'a': (0xE100, [O(150, 435, 120), [(150, 315), (150, B)]]),
    'b': (0xE101, [O(150, 280, 112), [(150, T), (150, 392)], [(150, 168), (150, B)]]),
    'c': (0xE102, [O(150, 120, 120), [(150, T), (150, 240)]]),
    'd': (0xE103, [[(80, B), (80, T), (320, T)]]),
    'e': (0xE104, [[(80, B), (80, T)], [(80, 280), (300, 280)]]),
    'f': (0xE105, [[(80, T), (80, B), (320, B)]]),
    'g': (0xE106, [[(80, T), (320, T), (320, B)]]),
    'h': (0xE107, [[(320, B), (320, T)], [(320, 280), (100, 280)]]),
    'i': (0xE108, [[(320, T), (320, B), (80, B)]]),
    'j': (0xE109, [[(60, T), (400, T)], [(230, T), (230, B)]]),
    'k': (0xE10A, [[(60, 330), (400, 330)], [(230, T), (230, B)]]),
    'l': (0xE10B, [[(60, B), (400, B)], [(230, B), (230, T)]]),
    'm': (0xE10C, [gelombang([80, 380], True)]),
    'n': (0xE10D, [gelombang([80, 380], False)]),
    'o': (0xE10E, [[(60, 280), (420, 280)]]),
    'p': (0xE10F, [[(80, B), (330, T)]]),
    'q': (0xE110, [[(80, T), (330, B)]]),
    'r': (0xE111, [O(200, 410, 130), [(330, 410), (330, B)]]),
    's': (0xE112, [gelombang([80, 300, 520], True)]),
    't': (0xE113, [gelombang([80, 300, 520], False)]),
    'u': (0xE114, [[(380, T), (80, T), (260, 280), (80, B), (380, B)]]),
    'v': (0xE115, [[(80, T), (380, T), (200, 280), (380, B), (80, B)]]),
    'w': (0xE116, [[(60, T), (230, 290), (400, T)], [(230, 290), (230, B)]]),
    'x': (0xE117, [gelombang([80, 380], False, atas=340), [(230, 340), (230, T)]]),
    'y': (0xE118, [O(190, 350, 125), [(315, 470), (315, 90), ('c', 315, 10, 360, B, 430, 30)]]),
    'z': (0xE119, [[(80, T), (80, B)], O(195, 290, 115)]),
    'ng': (0xE11A, [[(80, T), (360, T), (360, B)], [(80, B), (80, 220), ('c', 80, 300, 130, 330, 210, 330)]]),
    'tn': (0xE11B, [gelombang([80, 270, 460, 650], False)]),
    'A': (0xE11C, [O(150, 435, 120), [(150, 550), (150, B)]]),
    'B': (0xE11D, [O(150, 280, 112), [(150, T), (150, B)]]),
    'C': (0xE11E, [O(150, 120, 120), [(150, T), (150, B)]]),
    # Angka 0–9
    '0': (0xE120, [O(250, 430, 115), [(250, 315), (250, 40)], [(130, 40), (370, 40)]]),
    '1': (0xE121, [[(200, T), (200, B)]]),
    '2': (0xE122, [[(230, 470), (230, B)], [(230, 470), ('c', 230, 560, 420, 570, 420, 430), ('c', 420, 320, 300, 300, 230, 330)],
                   [(90, 460), ('c', 110, 540, 170, 560, 230, 520)]]),
    '3': (0xE123, [[(130, T), (460, B)], [(400, T), (265, 330)]]),
    '4': (0xE124, [[(160, 440), (300, T), (300, 90), ('c', 300, 10, 220, B, 160, 60)]]),
    '5': (0xE125, [[(380, T), (190, 90), ('c', 160, 10, 300, -10, 470, 80)]]),
    '6': (0xE126, [[(180, 300), (300, 545), (420, 300), (180, 300)], [(300, 300), (300, B)]]),
    '7': (0xE127, [[(130, B), (450, B), (290, 330), (130, B)], [(290, 330), (390, T)]]),
    '8': (0xE128, [[(110, 330), ('c', 110, 460, 190, 530, 260, 470), (450, B)]]),
    '9': (0xE129, [O(250, 280, 230)]),
}

def gambar(g, jalur):
    pen = g.glyphPen()
    for gores in jalur:
        x0, y0 = gores[0]; pen.moveTo((x0, y0))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: pen.lineTo(t)
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'round', 'round')
    g.removeOverlap()

def titik(g, x, y, r):
    pen = g.glyphPen(replace=False); k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None

for nama, (kode, jalur) in HURUF.items():
    g = f.createChar(kode, 'kn.' + {'A': 'Akap', 'B': 'Bkap', 'C': 'Ckap'}.get(nama, nama))
    gambar(g, jalur)
    if nama == '9': titik(g, 250, 280, 62); g.removeOverlap()
    g.left_side_bearing = SISI; g.right_side_bearing = SISI

sp = f.createChar(0x20, 'space'); sp.width = 300
nb = f.createChar(0xA0, 'nbspace'); nb.width = 300

import json
json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))  # dipakai buat-kanayatn.py untuk ukuran tulisan di perisai
f.generate(os.path.join(AKAR, 'fonts', 'AdilTalino-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'AdilTalino-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
