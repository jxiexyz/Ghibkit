# 04 Generate Video: gerakan minim slop

## Formula

Kamera terkunci + satu gerakan simpel per scene + hard cut cepat.
Kedalaman dibuat dari objek yang mendekat atau menjauh dari kamera,
bukan kameranya yang bergerak.

- Generate image-to-video 3-5 detik per scene dari panel sheet.
- Potong bagian terbaiknya ke durasi tabel, 1,0-1,9 detik per scene.
- Sambung hard cut semua. Tanpa dissolve, tanpa fade antar scene.
- Total sekitar 22 detik, 16 scene.
- Aksi penting atau dua tahap dikasih 1,7-1,9 detik.
  Insert cepat cukup sekitar 1,0 detik. Durasi tidak rata itu disengaja.

## Gerakan yang boleh, pilih SATU per scene

Awan bergulung, daun beterbangan, hujan turun, tetes jatuh riak meluas,
bunga goyang tipis, tangan memetik, tangan memotong, menuang, mengaduk
pelan, melipat, mendorong loyang, menarik loyang, api berkedip,
warna makanan berubah matang, uap naik, tirai goyang, hewan berjalan
pendek atau berkedip, makanan diangkat mendekati kamera.

Gerakan latar kecil boleh jalan terus di bawah aksi utama:
hujan, riak, api, uap, awan, tirai. Itu saja.

## Gerakan yang dilarang, ini sumber AI slop

- Kamera bergerak dalam bentuk apa pun: pan, tilt, zoom, dolly,
  tracking, handheld, push-in.
- Dua aksi utama dalam satu scene.
- Objek berubah wujud, meleleh, bertambah, berkurang, atau berganti warna
  selain perubahan matang yang memang direncanakan.
- Tangan bertambah, jari berubah jumlah, tangan tembus objek.
- Orang, wajah, atau hewan baru muncul di tengah scene.
- Gerakan cepat, berputar, melompat, atau melawan gravitasi.
- Background berubah bentuk, jendela bergeser, landscape berganti.

Kalau model mulai halu, jangan tambah prompt panjang. Sederhanakan
gerakannya: satu kata kerja, satu objek, arah yang jelas.

## Template prompt video per scene

    Animate this exact start frame in cozy-rainy-iyashikei-cel-v1 style.
    Locked-off static camera, no zoom, no pan, no camera movement.
    The scene begins in the BEFORE state shown in the frame.
    Only this motion: [SATU GERAKAN, contoh: the knife slowly cuts
    through the whole cake and the two halves separate slightly].
    Secondary motion only: [hujan / riak / api / uap / tirai].
    Keep the same clean cel shading, same colors, same composition,
    same hands and sleeve color, same number of objects.
    No new objects, no face, no text, no watermark, no morphing,
    no style change, no photorealism.

## Audio

- Pakai audio natural bawaan klip/video sebagai suara utama:
  angin, hujan, ruangan, suara aksi yang memang ada di klipnya.
- Jangan tambah efek suara buatan atau sintetis per aksi di post.
  Kedengeran dibuat-buat.
- Cukup level-matching lembut antar cut dan fade sangat pendek
  di batas cut biar tidak klik atau lompat volume.
- Musik background boleh, maksimal 15% volume, trim ke durasi final,
  fade in/out halus, jangan menutupi audio natural.
- Tanpa dialog, tanpa narasi.
- Kalau klip hasil generate bisu total, pakai satu bed ambience hujan
  natural yang jalan terus dari awal sampai akhir. Tetap jangan
  menambahkan efek aksi buatan satu per satu.

## Rakit final

- Satu file video final yang sudah disatukan, bukan per bagian.
- 16:9 full-frame, tanpa black bar, tanpa watermark, tanpa teks.
- Cek durasi total, jumlah scene 16, background terkunci,
  style sama, hujan nyambung, audio natural kedengeran di atas musik.
