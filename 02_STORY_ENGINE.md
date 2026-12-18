# 02 Story Engine: multi cerita, anti repetitif

Tujuan: tiap video cerita baru, tapi rasa dan strukturnya sama.
Yang dikunci itu style, kamera, dan ritmenya. Yang diganti itu ceritanya.

## Cara pilih cerita, pilih satu cara saja

Cara cepat, pakai script:

    python3 engine/pick_story.py
    python3 engine/pick_story.py --commit

Script memilih satu seed cerita dari `engine/story_bank.json` yang makanan,
setting, dan aksennya tidak dipakai di 5 cerita terakhir di
`templates/rotation_log.csv`. `--commit` mencatat pilihan itu ke log
supaya cerita berikutnya tidak mengulang.

Cara manual: baca log, pilih seed yang belum dipakai, tulis brief-nya
pakai `templates/story_brief.md`.

## Aturan anti repetitif

- Dilarang mengulang makanan utama yang sama dalam 5 cerita terakhir.
- Dilarang mengulang kombinasi setting + makanan yang pernah dipakai.
- Ganti minimal 3 dari 5 ini tiap cerita: setting, bahan utama, makanan,
  minuman, aksen warna/bunga, hewan pendamping, warna lengan sweater.
- Opening jangan selalu sawah badai. Rotasi: sawah, kebun teh, sungai desa,
  hutan bambu, pantai mendung, jalan desa, atap rumah, ladang bunga.
- Payoff jangan selalu angkat makanan ke kamera. Rotasi: belah dua,
  tarik mulur, tuang saus, tabur topping, uap naik, gigitan pertama
  ditahan, sendok pertama diangkat. Tetap berhenti sebelum dimakan habis.
- Catat tiap cerita yang sudah dibuat ke `templates/rotation_log.csv`.
  Tanpa log, engine akan mengulang. Log itu ingatannya.

## Struktur cerita yang selalu sama

Total sekitar 22 detik, 16 scene, hard cut, durasi tidak rata 1,0-1,9 detik.

- Scene 1-6, di luar: cuaca datang, aksen merah, bahan utama ditemukan/dipetik.
- Scene 7-12, di dalam: bahan disiapkan, proses masak, perubahan wujud makanan.
- Scene 13: napas. Jendela hujan, hewan pendamping, uap. Gerakan paling minim.
- Scene 14-16, payoff: makanan dibuka/dipotong, minuman dituang,
  close-up makanan diangkat. Berhenti sebelum habis dimakan.

Sebab-akibat wajib nyambung: bahan yang dipetik di scene awal adalah bahan
yang dimasak di tengah dan dimakan di akhir. Props yang sama muncul lagi
minimal 3 kali biar 16 potongan cepat terasa satu cerita.

## Satu cerita = satu brief terkunci

Sebelum bikin sheet, kunci dulu di brief, tidak boleh berubah di tengah:

- Judul, setting, cuaca pembuka
- Bahan utama dan jumlahnya, contoh tepat 3 stroberi, 1 daifuku hero
- Makanan akhir dan minuman pendamping
- Warna lengan sweater, hewan pendamping kalau ada
- Rumah, jendela, landscape di luar jendela
- Aksen merahnya apa: torii, jembatan, bunga, buah, payung, lampion

Kalau brief belum terkunci, jangan generate sheet. Sheet yang berubah-ubah
di tengah adalah sumber utama AI slop.
