# Kit Cozy Rainy Iyashikei Cel

Kit buat agent Muse bikin video cozy rainy day anime yang style-nya konsisten,
gerakannya minim AI slop, dan ceritanya tidak itu-itu saja.
Style codename: `cozy-rainy-iyashikei-cel-v1`

## Workflow, cuma 3 langkah. Jangan overthink.

1. **Pilih cerita** pakai `02_STORY_ENGINE.md` atau jalankan `engine/pick_story.py`.
   Satu cerita baru, jangan ulang makanan/setting yang baru dipakai.
2. **Bikin sheet dulu, 16 panel.** Ikuti `03_SHEET_16.md`.
   Setiap panel adalah keadaan SEBELUM aksi. Belum dipotong, belum dituang,
   belum matang, belum dibuka. Aksi terjadi di video, bukan di sheet.
3. **Generate videonya** per scene dari panel sheet, ikuti `04_VIDEO_GENERATE.md`.
   Kamera diam total, satu gerakan simpel per scene, hard cut, total sekitar 22 detik.

Sebelum kirim hasil, cek `05_QC_REJECT.md`. Kalau ada satu saja yang kena
daftar reject, perbaiki scene itu saja, jangan ulang semua.

## Urutan baca buat agent

1. `AGENT_PROMPT.txt` - tempel ini sebagai instruksi utama agent.
2. `01_STYLE_LOCK.md` - style, palet, detail per elemen. Tidak boleh berubah.
3. `02_STORY_ENGINE.md` - cara pilih cerita baru yang tidak repetitif.
4. `03_SHEET_16.md` - cara bikin sheet 16 panel yang konsisten.
5. `04_VIDEO_GENERATE.md` - prompt video per scene, audio, rakit final.
6. `05_QC_REJECT.md` - checklist tolak hasil yang slop/halu.

## Aturan yang tidak bisa ditawar

- Style sama persis di semua scene dan semua cerita. Yang berubah cuma ceritanya.
- Kamera diam total. No pan, tilt, zoom, dolly, tracking, handheld.
  Background awal dan akhir scene sama persis, geser 0 pixel.
- Panel sheet = sebelum aksi. Kue masih utuh sebelum dipotong.
  BUKAN sudah terpotong. Teh belum dituang. Adonan belum matang.
- Satu scene satu gerakan utama, plus satu gerakan kecil latar
  (hujan, riak, api, uap, tirai). Tidak ada gerakan lain.
- Tanpa watermark, teks, logo, wajah, orang utuh, black bar.
- Audio natural bawaan klip. Jangan tambah efek suara buatan per aksi.
