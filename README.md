# Portofolio Muh. Fikry Haykhal

Panduan untuk membuka, mengubah, dan memasang halaman portofolio ini.

## Isi folder

| Nama | Isinya |
|---|---|
| `index.html` | Halaman portofolionya. Hampir semua perubahan dilakukan di sini. |
| `logo/` | Logo atau gambar game: `asep.png`, `taro.png`, `kael.jpg`, `debugcase.png`, `kelapa.jpg`, `b-one.png`. |
| `sumber/` | Kode Python yang menghasilkan `index.html`. Hanya perlu untuk mengubah gambar kucing dan tulisan besar. |
| `arsip/` | Versi-versi lama. Tidak dipakai halaman, jadi boleh dihapus. |

## Melihat halaman

Klik dua kali `index.html`. Halaman terbuka di browser. Internet hanya diperlukan untuk memuat jenis hurufnya.

## Sebelum mengubah

1. Salin `index.html` menjadi `index-cadangan.html`. Kalau ada yang rusak, Anda tinggal kembali ke salinan itu.
2. Buka `index.html` dengan [VS Code](https://code.visualstudio.com) atau Notepad.
3. Tekan `Ctrl+F` dan cari teks yang ingin diubah.
4. Ubah hanya tulisan di antara tanda `>` dan `<`, atau alamat di dalam `href="..."`.
5. Simpan dengan `Ctrl+S`, lalu tekan `F5` di browser.

Setiap bagian punya penanda yang bisa dicari:

| Cari teks ini | Bagian |
|---|---|
| `BAGIAN PEMBUKA` | Tulisan Portofolio, kucing astronot, dan meteor |
| `SOSIAL MEDIA` | Tulisan besar "Temukan saya di sini" dan kalimat di bawahnya |
| `KARTU AKUN 1` | Instagram @muhammadfikryhaykhal dan TikTok @fkryhaykhal |
| `KARTU AKUN 2` | Instagram konsultasi, @kd.consultant.academic |
| `KARTU AKUN 3` | TikTok @p.rdxxxxx |
| `KARTU AKUN 4` | Instagram @hmtistore22 |
| `KARTU AKUN 5` | GitHub mufihal |
| `KUCING DAN HANDPHONE` | Kucing yang memegang handphone "klik here" |
| `JUDUL GAME` | Tulisan besar "Game saya" |
| `KARTU GAME` | Kartu Asep, TaroCat, Kael, DebugCase, Kelapa Simulator, dan B'One |
| `KAKI HALAMAN` | Nama dan tahun di paling bawah |

## Mengubah nama, kalimat, atau tahun

Cari tulisannya, lalu ganti. Contoh untuk tahun:

```html
<footer>Muh. Fikry Haykhal, 2026</footer>
```

Nama juga dipakai sebagai judul tab browser. Cari `<title>` untuk menggantinya.

Tulisan besar "Portofolio", "Temukan saya di sini", dan "Game saya" adalah gambar, jadi tidak bisa diganti dengan cara ini.

## Mengubah tautan sosial media

Satu alamat dipakai di beberapa tempat, yaitu di tombol dan di setiap gambar pada kartunya. Karena itu gunakan ganti semua:

1. Tekan `Ctrl+H`.
2. Isi kotak pertama dengan alamat lama, misalnya `https://www.instagram.com/muhammadfikryhaykhal`.
3. Isi kotak kedua dengan alamat baru.
4. Pilih **Replace All** (Ganti Semua).

Setelah itu ganti juga nama akun yang tampil di kartu, misalnya `@hmtistore22`. Nama akun yang panjang punya tanda `<wbr>` di tengahnya, yaitu tempat nama boleh turun ke baris berikutnya.

> **Periksa dulu:** alamat Instagram pribadi di KARTU AKUN 1 diambil dari kredit di game dan belum dipastikan benar. Klik tombolnya sekali untuk memastikan.

## Memakai foto postingan asli

Gambar di kartu akun sekarang berupa ilustrasi kucing. Untuk menggantinya dengan foto:

1. Buat folder baru bernama `posts` di sebelah `index.html`, lalu simpan foto di dalamnya, misalnya `posts/foto1.jpg`. Gunakan nama tanpa spasi dan ukuran di bawah 300 KB supaya halaman tetap cepat.
2. Cari kartunya, misalnya `KARTU AKUN 2`. Di bawahnya ada baris `gambar 1` sampai `gambar 6`.
3. Hapus satu baris gambar itu seluruhnya, lalu ganti dengan:

```html
<!-- gambar 1 --><a class="post" target="_blank" rel="noopener" href="ALAMAT-POSTINGAN"><img src="posts/foto1.jpg" alt="Isi singkat foto"></a>
```

Foto tegak paling cocok: 4:5 (misalnya 1080 x 1350) untuk Instagram dan GitHub, 9:14 untuk TikTok. Bagian tepi foto yang tidak pas akan terpotong otomatis.

Usahakan minimal enam gambar per kartu supaya barisnya cukup panjang untuk bergeser.

## Mengubah game

**Mengganti logo:** simpan gambar baru di folder `logo` dengan nama yang sama. Gambar persegi paling cocok.

**Menambah game:** salin contoh ini, tempel tepat setelah `</a>` milik kartu B'One, lalu ubah alamat, logo, nama, dan keterangannya:

```html
<a class="card" target="_blank" rel="noopener" href="ALAMAT-GAME"><span class="pic v"><img src="logo/nama-file.png" alt="Logo Nama Game"></span><h3>Nama Game</h3><p>Main di browser</p></a>
```

Di layar lebar satu baris memuat tiga kartu, dan di tablet dua. Baris yang tidak penuh otomatis berada di tengah.

**Menghapus game:** hapus kartunya, dari `<a class="card"` sampai `</a>`.

## Kucing dan handphone

Kartu akun disembunyikan sampai pengunjung mengklik handphone yang dipegang kucing. Klik kedua pada handphone memasukkan kartunya kembali.

Untuk mengganti tulisan di layar handphone, cari `>klik<`, `>here<`, atau `>lagi<`, lalu ubah katanya. Pakai kata pendek, sekitar lima huruf, supaya muat.

Kalau suatu saat kartu ingin langsung terlihat tanpa kucing, hapus baris `kartu.forEach(k=>k.hidden=true);pg.hidden=false;`.

## Mengubah kecepatan geser kartu

Cari `dt*.028`. Angka lebih besar membuatnya lebih cepat, misalnya `dt*.05`. Angka lebih kecil membuatnya lebih pelan.

## Mengubah gambar kucing atau tulisan Portofolio

Bagian ini memerlukan [Python](https://www.python.org/downloads/) dan sedikit pengalaman dengan kode. Tidak ada paket tambahan yang perlu dipasang.

| Berkas | Isinya |
|---|---|
| `sumber/buat.py` | Susunan halaman, tautan, warna, dan animasi |
| `sumber/camp.py` | Semua tulisan besar, meteor, dan adegan kucing astronot |
| `sumber/cats.py` | Bentuk kucing dan ekspresinya |
| `sumber/feed.py` | Gambar di kartu akun |
| `sumber/hp.py` | Kucing yang memegang handphone |
| `sumber/astro.py` | Helm, baju astronot, roket, planet, dan batu bulan |
| `sumber/art.py` | Bentuk dasar yang dipakai berkas lain |

Buka Terminal di folder PORTO, lalu jalankan:

```
python sumber/buat.py
```

> **Awas:** perintah ini membuat ulang `index.html` dan menghapus semua perubahan yang Anda tulis langsung di sana. Pilih satu cara saja: ubah `index.html` langsung, atau ubah berkas di `sumber`.

## Memasang di internet

Yang perlu diunggah hanya `index.html` dan folder `logo`, ditambah `posts` kalau sudah dipakai. Pertahankan susunan foldernya.

Layanan yang sudah Anda pakai untuk game, yaitu Vercel (TaroCat) dan Cloudflare (Asep), bisa menampung halaman ini juga. Buat proyek baru di sana supaya game Anda tidak tertimpa.

## Kalau ada masalah

| Yang terjadi | Yang perlu dicek |
|---|---|
| Logo atau foto tidak muncul | Nama berkas harus sama persis, termasuk huruf besar kecil dan akhiran `.png` atau `.jpg`. |
| Tampilan berantakan setelah diubah | Biasanya ada tanda `<`, `>`, atau `"` yang ikut terhapus. Kembalikan dari `index-cadangan.html`. |
| Perubahan tidak terlihat | Pastikan berkas sudah disimpan, lalu tekan `Ctrl+F5`. |
| Kartu tidak bergeser | Geseran berhenti saat kursor ada di atas kartu, atau kalau animasi dimatikan di pengaturan Windows. |
