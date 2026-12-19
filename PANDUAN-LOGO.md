# brogrammer.id — Panduan Logo (ringkas)

## 1. Logo
- **Ide:** huruf b yang kokoh + titik oranye sebagai titik domain `.id`. Batang, dinding bowl, dan diameter titik sama lebar (satu sistem proporsi).
- **Versi:** horizontal (utama, header blog) · stacked (poster, merchandise) · simbol (favicon, avatar) · wordmark saja.
- **File:** `svg/` master berwarna dan reversed · `mono/` satu warna (hitam, putih, navy) · `png/` transparan untuk dokumen dan sosmed · `web/` favicon dan ikon.
- **Wordmark:** Inter Display (SemiBold untuk versi warna, Medium untuk reversed), sudah jadi path. Jangan diketik ulang.

## 2. Ruang bebas
- **Simbol:** 2 × lebar batang b di semua sisi.
- **Horizontal dan stacked:** 1 × tinggi huruf kecil "o" pada wordmark di semua sisi.

## 3. Ukuran minimum
| Versi | Layar | Cetak |
|---|---|---|
| Horizontal | 140 px lebar | 35 mm lebar |
| Stacked | 120 px lebar | 30 mm lebar |
| Simbol | 24 px (di bawah itu pakai file `symbol-small` atau `favicon`) | 8 mm |
| Favicon | 16 px (file `web/favicon.*`, sudah versi kecil di atas tile navy) | — |

## 4. Warna
| Nama | HEX | RGB | CMYK (perkiraan) |
|---|---|---|---|
| Ink (utama) | #0B1F33 | 11, 31, 51 | 78, 39, 0, 80 |
| Signal (aksen, hanya titik) | #F26A1B | 242, 106, 27 | 0, 56, 89, 5 |
| Slate (huruf ".id", teks sekunder) | #5B6B7B | 91, 107, 123 | 26, 13, 0, 52 |
| Paper (latar hangat) | #F7F5F0 | 247, 245, 240 | 0, 1, 3, 3 |

- CMYK di atas hasil konversi sederhana. Cocokkan dengan proof percetakan, belum ada kode Pantone.
- **Kontras:** Ink di putih 16.7:1 · Slate di putih 5.5:1 · Signal di putih 3.1:1 (cukup untuk elemen grafis seperti titik, **jangan** untuk teks kecil) · Signal di Ink 5.5:1 · putih di Ink 16.7:1.
- **Pasangan yang disetujui:** warna di putih atau Paper · reversed (putih + titik Signal) di Ink · hitam atau putih satu warna di latar apa pun yang tenang · satu warna Ink untuk dokumen monokrom.
- Di foto: pakai versi putih atau hitam di area tenang, atau versi dengan tile (avatar, app icon).

## 5. Tipografi
- Judul: Inter Display SemiBold · Isi: Inter Regular dan Medium · Fallback web: `system-ui, sans-serif`.
- Lisensi: Inter memakai SIL Open Font License, aman untuk logo dan penggunaan komersial.

## 6. Jangan
- Jangan diregangkan atau dipipihkan, dan jangan diputar.
- Jangan ubah warna di luar palet. Titik selalu Signal pada versi warna.
- Jangan tambah bayangan, outline, gradien, atau efek.
- Jangan pisahkan titik dari huruf b pada simbol, dan jangan ubah jarak atau ukuran bagian lockup.
- Jangan taruh di latar ramai tanpa tile.
- Jangan pakai versi berwarna Ink di atas latar gelap. Pakai versi reversed.

## 7. Pemasangan cepat (web)
```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0B1F33">
```
Semua file ada di folder `web/`. Header blog: pakai `svg/brogrammer-horizontal-color.svg` (tinggi tampil sekitar 32–40 px).

## 8. Catatan
- Cek merek dagang dan pencarian gambar terbalik sebelum dipakai komersial, karena kemiripan tidak bisa saya jamin.
- Versi kecil (`symbol-small`) punya batang dan titik lebih tebal agar tetap jelas di 16–24 px.
- Versi reversed sengaja dibuat sedikit lebih tipis untuk melawan efek irradiation di latar gelap.
