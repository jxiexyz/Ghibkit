# 03 Sheet 16 Panel: bikin ini dulu, sebelum video

Sheet adalah kontrak visualnya. Video tinggal menganimasikan sheet.
Kalau sheet-nya konsisten, videonya hampir pasti konsisten.
Kalau sheet-nya sudah slop, jangan generate video, perbaiki sheet-nya.

## Format sheet

- Satu gambar sheet, grid 4x4, 16 panel, baca kiri ke kanan, atas ke bawah.
- Tiap panel landscape 16:9. Sheet bersih tanpa teks, tanpa nomor,
  tanpa watermark, buat dilampirkan ke model video.
- Kalau perlu versi berlabel buat manusia, bikin file terpisah.
  Jangan campur label ke sheet bersih.
- Panel sheet juga dipotong jadi 16 start frame per scene buat
  image-to-video. Potong dari sheet yang sama, jangan generate ulang
  satu-satu, biar rumah, tangan, dan warna tidak drift antar scene.

## ATURAN PALING PENTING: panel = sebelum aksi

Setiap panel menunjukkan keadaan SEBELUM aksi terjadi.
Video yang melakukan transformasinya di dalam shot:
keadaan awal, lalu aksi, lalu hasil, lalu hard cut.

Contoh yang BENAR:
- Kue masih UTUH, pisau baru menyentuh permukaan, lalu pisau memotong.
- Teko tegak di samping cangkir KOSONG, lalu teko miring dan teh mengalir.
- Adonan masih PUCAT di oven, lalu matang jadi keemasan.
- Loyang masih DI LUAR oven, lalu didorong masuk.
- Tangan memegang kayu DI LUAR tungku, lalu kayu ditaruh, tangan mundur.
- Buah masih di pohon, tangan meraih belum menyentuh, lalu dipetik.
- Daifuku masih BULAT UTUH, benang baru menyentuh atasnya, lalu dibelah.

Contoh yang SALAH, tolak panelnya:
- Kue sudah terpotong di panel. Tidak ada aksi tersisa buat dianimasikan.
- Teh sudah di cangkir. Roti sudah keemasan. Buah sudah di keranjang
  padahal scene-nya memetik.
- Hasil akhir scene sebelumnya dipakai ulang sebagai panel scene berikutnya
  tanpa keadaan awal baru.

Tes cepat per panel: tanya "gerakan apa yang akan terjadi dari gambar ini?"
Kalau jawabannya tidak jelas atau aksinya sudah selesai, panelnya salah.

## Konsistensi sheet

- Rumah, jendela, landscape di luar jendela sama di semua panel indoor.
- Tangan POV sama, warna lengan sweater sama, tidak ada wajah.
- Hewan pendamping sama, muncul di panel yang direncanakan saja.
- Jumlah props tetap: kalau brief bilang 3 stroberi dan 1 daifuku hero,
  panel mana pun tidak boleh jadi 5 stroberi atau 2 daifuku.
- Aksen merah satu saja per panel outdoor, jangan rame.
- Ukuran shot berganti: wide, medium, close-up, extreme close-up, wide lagi.
- Tiap panel satu aksi yang akan terjadi, plus satu gerakan latar kecil:
  hujan, riak, api, uap, tirai, awan.

## Tabel scene wajib menyertai sheet

Isi `templates/scene_table.md` sebelum generate video. Kolomnya:
nomor, durasi, shot, keadaan awal di panel, aksi di video, keadaan akhir.
Kalau satu baris tidak bisa diisi dengan jelas, scene itu belum siap.
