# Alih Aksara Kanayatn

Kode sumber situs **[aksara.terus.in/kanayatn](https://aksara.terus.in/kanayatn/)**: alat gratis untuk menulis aksara Kanayatn (Orop Kanayatn), aksara alfabet untuk bahasa Dayak Kanayatn di Kalimantan Barat.

Aksara Kanayatn dirumuskan dalam lokakarya Institut Kajian Budaya Kalimantan Barat bersama Yayasan Kartidaya. Satu huruf Latin ditulis dengan satu huruf Kanayatn; ada huruf khusus **ng**, huruf gabungan **tn**, dan angka sendiri. Huruf **a, b, c** punya bentuk kapital (garis tegak menembus lingkaran) dan bentuk kecil (lingkaran berongga).

Aksara Kanayatn **belum ada di Unicode**. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Adil Talino** buatan situs ini. Di perangkat tanpa font itu, teks yang disalin tampil sebagai kotak.

- **Alih aksara**: ubah tulisan Latin ke aksara Kanayatn dan sebaliknya.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Kanayatn, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Kanayatn**: semboyan dan ungkapan Dayak Kanayatn.

## Font Adil Talino

| Kode | Huruf |
|---|---|
| U+E100–U+E119 | a–z (huruf kecil) |
| U+E11A | ng |
| U+E11B | tn (huruf gabungan) |
| U+E11C–U+E11E | A, B, C (bentuk kapital) |
| U+E120–U+E129 | angka 0–9 |

Huruf lain tidak membedakan kapital, jadi huruf kapitalnya memakai kode huruf kecil. Bentuk hurufnya mengikuti tabel aksara Kanayatn di Wikimedia Commons (Berkas:Aksara Kanayatn-01.jpg), digambar ulang dengan goresan bulat. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`). Rentang U+E100 dipilih agar tidak bertabrakan dengan font Tambo Alam (aksara Minangkabau, U+E000–U+E01F).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraKanayatn.alihAksara(teks)`, `AksaraKanayatn.analisis(teks)`, `AksaraKanayatn.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-kanayatn.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Adil Talino**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
