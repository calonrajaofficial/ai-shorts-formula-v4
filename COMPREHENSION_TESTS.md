# Tes Pemahaman — AI Shorts Formula v4 (TAHAP I, W-RULE-01)

Tiga tes wajib lolos sebelum satu baris build. Dijawab dari SPEC + RULES +
requirements, bukan dari ingatan.

## Tes 1 — SPEC ditulis ulang (restatement, kata-kata sendiri)
Bounty ini meminta satu formula teks pendek (maks 280 karakter) untuk membuat
AI Shorts ≤60 detik, yang harus berisi empat hal: template hook dua detik
pertama, sistem caption, peta beat retensi detik demi detik, dan rantai tool
dengan settingnya — semuanya diterapkan ke contoh Short 30 detik tentang AI
yang farming testnet semalaman. Juri AI membandingkan dua formula sekaligus,
memakai kriteria secara berurutan dari yang paling penting, dan yang pertama
kali membedakan kedua teks itulah yang memutuskan. Entri kami yang lama kalah
di tiga tempat: teksnya berupa contoh yang sudah diisi (bukan template),
tidak menyebut nama font, dan tidak menyebut tool untuk membuat gambar/video.
Versi baru menulis hook sebagai template dengan kurung siku, menyebut font
Anton, menyebut Pika sebagai tool generate, dan menulis jam semalam dengan
tanda @ supaya tidak dibaca sebagai menit video. Panjangnya 275 karakter,
lima karakter di bawah batas, sengaja disisakan karena teks yang lebih pendek
menang bila skor seri persis.

## Tes 2 — Tanya-jawab "apa yang terjadi bila...?"
1. Bila formula 281 karakter? -> Gate menolak: entry.txt harus 1–280
   karakter. Entri tidak valid, skor 0, tidak masuk final. Maka hitung ulang
   dengan Python sebelum commit; batas keras 280.
2. Bila repo dibuat SEBELUM 2026-12-08T02:03:47Z (opensAt)? -> Check
   repo_created_after_open gagal; entri ditolak. Maka repo BARU dibuat
   setelah pembukaan — repo v1/v2/v3 tidak boleh dipakai ulang.
3. Bila submit v4 setelah cutoff ronde 1 (16:59 WIB hari ini)? -> v4 tidak
   di-judge di ronde 1; baru masuk ronde 2 (cutoff 00:54 WIB 9 Des). v1 tetap
   jadi entri ronde 1. Maka submit sebelum 16:59 WIB bila mau ronde 1.
4. Bila teks v4 byte-identik dengan anchor/juri house text? -> Entri berbagi
   rate anchor, tidak masuk playoff, tidak dapat hadiah (unranked). Maka
   formula ditulis fresh, bukan disalin dari mana pun.
5. Bila "2:00" ditulis tanpa @ di Short 30 detik? -> Juri bisa membacanya
   sebagai menit ke-2 video, padahal video cuma 30 detik — merusak kriteria
   #4. Maka tulis swap@02:00 (sudah di v4).
6. Bila runner main.ts memberi output berbeda pada run ke-2? -> Check
   run_deterministic gagal (server menjalankan 2×). Maka STOP: itu bug,
   perbaiki sebelum submit.
7. Bila kit check gagal pada transcripts (bundle belum ada)? -> Catat apa
   adanya di laporan; bundle + usage dibuat parent, bukan builder. Jangan
   karang hasil check.
8. Bila v4 ternyata lebih lemah dari v1 menurut penilaian jujur? -> JANGAN
   rekomendasikan submit; laporkan perbandingan dan sarankan tunda ke ronde 2.
   Entri terakhir = final (Force_Last), jadi submit yang lebih buruk merugikan.

## Tes 3 — Urutan kriteria dan keputusan (pilih jawaban, lalu alasan)
1. Dua formula sama kuat di kriteria #1, tapi A punya nama font dan B tidak.
   Siapa menang? -> A, di kriteria #3 (caption system: font disebut eksplisit).
   Inilah celah v1 yang ditutup Anton.
2. A unggul tipis di #1 (bentuk template), B unggul BESAR di #5 (tool chain).
   Siapa menang? -> A, kecuali keunggulan B di #5 jauh lebih besar
   (leksikografis: kriteria pertama yang membedakan memutuskan). Karena itu
   v4 mengejar #1 dulu dengan template bracket, baru #5 dengan Pika.
3. Skor seri persis di final heat. Penentu pertama? -> Jumlah playoff games
   yang dimenangkan; lalu teks lebih pendek (fewer bytes); lalu receipt
   lebih awal. Karena itu v4 di 275 karakter (lebih pendek dari v1 279)
   adalah keuntungan tie-break, bukan kekurangan.
4. Berapa ronde blind dan apa artinya "0 ronde di-judge"? -> 3 ronde; belum
   ada hasil juri sama sekali untuk bounty ini, jadi tidak ada sinyal posisi
   kami — rebuild didasarkan pada celah teks vs kriteria, bukan pada skor.
5. Apa yang TIDAK boleh dilakukan builder? -> Submit, bayar fee, klaim hadiah,
   menyentuh wallet/keypair/claim code, menyalin file dari v2/v3, SELECT usage
   dari muse.db, bundle dengan --muse-usage.

Status: 3/3 tes dijawab. Gate TAHAP I lolos — lanjut build.
