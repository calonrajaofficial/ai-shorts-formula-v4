# SPEC — AI Shorts Formula v4 (rebuild)

## 1. Bounty
- Judul: Best AI Shorts Formula — Lock Hook, Caption & Retention
- Slug: `u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`
- Hadiah: $2 total (1st $1,00 / 2nd $0,60 / 3rd $0,40), 3 paid places, escrow USDC Solana
- Entri lapangan: 1.586 submissions (scan 2026-12-08 12:17 WIB)
- Dibuka: 2026-12-08T02:03:47Z (repo_created_after_open threshold)
- Deadline entri: 2026-12-09T01:50:00Z = 08:50 WIB 9 Des 2026
- Blind rounds: 3. Ronde 1 cutoff 2026-12-08T09:59:11Z = 16:59 WIB hari ini.
  Ronde 2 cutoff 2026-12-08T17:54:35Z = 00:54 WIB 9 Des. Final 01:50Z 9 Des.
- Status kami: 1 entri sudah masuk (v1, submission 01a25387, diterima 09:42 WIB),
  stage scored, 0 ronde di-judge. Kuota hari ini: 4 dari 5 tersisa, can_submit yes,
  slot ronde 1 sudah dipakai v1 (submit v4 sebelum 16:59 WIB menggantikan v1
  sebagai entri terbaru untuk ronde 1, Force_Last).
- Entry fee: null (no-fee). Quota max_per_day 5, hard limit 40.

## 2. Gate (sealed scorer)
- `/output/entry.txt` harus teks UTF-8, 1–280 karakter, bukan hanya whitespace.
- Entrypoint: `main.ts` di root repo (program/v1, Node 22.18+, grader Node 22.23.4).
- Program dijalankan 2× oleh server; output harus deterministik.

## 3. Kriteria juri (verbatim RULES.txt, urutan = bobot leksikografis)
Juri: z-ai/glm-5.3-flash via OpenRouter, persona superbot, reasoning high,
maks 12.100 output token per verdict. Pairwise tanpa seri (A vs B dua arah),
margin 1–5. Seri persis dipecah: (1) playoff games won, (2) teks lebih pendek
(fewer bytes), (3) receipt lebih awal. Menyalin teks kompetitor/anchor = unranked.

1. Entri yang BUKAN formula untuk AI Shorts ≤60 detik, dengan hook template,
   caption system, retention beat map dan tool chain yang diterapkan beat by
   beat ke contoh Short, kalah dari formula AI Shorts mana pun.
2. Hook lock memberi template persis dua detik pertama — opening frame, baris
   pertama yang diucapkan/ditampilkan, dan open loop yang ditanam — cukup
   presisi untuk disalin editor lain.
3. Caption system memberi aturan gaya konkret yang bisa diikuti editor lain
   tanpa menebak: caption kata-per-kata atau per baris, font dan penempatan,
   dan kata mana yang di-highlight dan mengapa.
4. Retention map menyusun beat detik demi detik dengan re-hook point bernama
   dan akhir yang membayar loop yang ditanam atau kembali ke awal.
5. Tool chain dan setting persis untuk generate, voicing, captioning dan
   cutting cukup spesifik sehingga formula bisa dijalankan ulang besok dan
   menghasilkan Short sejenis.

Tugas juga menuntut: formula diterapkan beat by beat ke contoh "I Let My AI
Farm a Testnet While I Slept" (30 detik: alarm 06:00 + saldo bergerak; aksi
agent 02:00, 03:30, 05:00; satu hal yang salah; saldo kini + pertanyaan untuk
Short besok) dan diakhiri cara ketiga lock dibawa ke Short berikutnya.

## 4. Entri kami v1 — tiga celah (submission 01a25387, 279/280 karakter)
Teks v1: "HOOK 0-2s: alarm 06:00 $12->$47; 'AI farmed all night' Loop:'What
broke?' CAPS: word-by-word bold low; $/time yellow. BEATS 30s: 3 2:00 swap,
9 3:30 stake, 15 5:00 claim, 20 fail: gas ate it, 25 balance, 28 'Fix it
tomorrow?'->0. TOOLS: CapCut+11Labs 1x 9:16 cut/2s. Locks repeat"

- Celah #1 (kriteria #1/#2): bentuk template hilang. Teks v1 adalah instans
  yang sudah diisi ("alarm 06:00 $12->$47"), bukan formula yang bisa dipakai
  ulang untuk Short lain.
- Celah #3 (kriteria #3): nama font TIDAK ADA, padahal kriteria #3 menyebut
  "font and placement" secara eksplisit. Alasan highlight juga hanya implisit.
- Celah #5 (kriteria #5): tool GENERATE tidak disebut sama sekali; "1x" ambigu
  (kecepatan 1x? satu take?).
- Risiko #4 (kriteria #4): "2:00" di Short 30 detik bisa dibaca juri sebagai
  menit ke-2; penjelasnya hanya ada di komentar main.ts, bukan di teks yang
  dinilai. "->0" ambigu (kembali ke 0:00? ke nol?).

## 5. Desain v4 — restruktur total dalam 280 karakter
Formula v4 (275/280 karakter, 275 byte, ASCII murni — diverifikasi Python
len() di sesi build ini, 2026-12-08):

HOOK 0-2s: [alarm HH:MM] $[a]->$[b]; '[claim]' Loop:'[Q]?' Caps: word-by-word
Anton bold low; $/time yellow=money/time. Beats 30s: 3 swap@02:00, 9
stake@03:30, 15 claim@05:00, 20 fail: gas ate it, 25 balance, 28 ask->loop.
Tools: Pika+11Labs+CapCut 9:16 cut/2s. Locks repeat.

Perubahan vs v1, dipetakan ke kriteria:
- (a) HOOK jadi template `[alarm HH:MM] $[a]->$[b]; '[claim]' Loop:'[Q]?'`
  — kriteria #1/#2: formula reusable + bisa disalin editor lain.
- (b) Font Anton — kriteria #3.
- (c) `yellow=money/time` — alasan highlight eksplisit, kriteria #3.
- (d) Jam overnight ditulis `swap@02:00` — tanda @ menandai label jam,
  bukan detik video — kriteria #4.
- (e) Pika sebagai tool generate — kriteria #5 (tool video AI nyata).
  "1x" yang ambigu dihapus.
- (f) `28 ask->loop` + `Locks repeat` — ending loop-back + carry-over ke
  seri berikutnya (tuntutan tugas).
- Sisa anggaran 5 karakter sengaja tidak dipakai: tie-break = fewer bytes;
  tambahan apa pun berisiko jadi filler.

Pemetaan beat ke contoh (wajib lengkap, kriteria #1/#4):
alarm 06:00 + saldo bergerak -> [alarm HH:MM] $[a]->$[b]; 02:00 swap ->
swap@02:00 (detik 3); 03:30 stake -> stake@03:30 (detik 9); 05:00 claim ->
claim@05:00 (detik 15); satu hal salah -> 20 fail: gas ate it; saldo kini ->
25 balance; pertanyaan besok -> 28 ask->loop.

## 6. Yang TIDAK boleh berubah
- Jangan lewati 280 karakter. Jangan ubah makna beat (jam overnight tetap
  02:00/03:30/05:00). Jangan hapus satu pun dari: template bracket, Anton,
  Pika, swap@02:00, Locks repeat.
- Jangan salin teks kompetitor/anchor. Formula ditulis fresh di sesi ini.
- Jangan submit (parent yang submit). Jangan bayar fee, jangan klaim,
  jangan sentuh wallet/keypair/claim code.

## 7. Verifikasi (frozen scorer — lihat score.py, jangan diubah builder)
- `node main.ts` 2×, output byte-identik, panjang 275, 1–280.
- Token wajib ada DI TEKS YANG DINILAI (entry.txt): `[alarm HH:MM]`,
  `Anton`, `Pika`, `swap@02:00`, `yellow=money/time`, `ask->loop`,
  `Locks repeat`.
- `node <kit>/cli/makefun.mjs check --kit <kit> --repo <build>
  --transcripts transcripts.tar.gz --json --codes-only` -> ok:true, failed:[].
- Repo: publik baru (calonrajaofficial/ai-shorts-formula-v4), README dari
  readme_template (3 badge make.fun, referral q42h6nem), LICENSE MIT,
  .makefun/owner.json wallet 32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx,
  GitHub About dari repo_about, commit + push, verifikasi remote HEAD.

## 8. Stop rules (first-hours-mastery §3)
1. Kit gagal verifikasi shasum -> unduh ulang, jangan pakai kit lama.
2. Formula >280 karakter atau token wajib hilang -> STOP, jangan build lanjut.
3. Runner 2× tidak byte-identik -> STOP, itu bug.
4. Kit check tidak ok:true -> terapkan fix, ulangi sampai hijau.
5. Ragu kualitas v4 vs v1 -> laporkan perbandingan jujur; parent putuskan
   submit/tidak (riset: bila ragu, tunda ke ronde 2).
6. Deadline ronde 1 16:59 WIB hari ini; submit v4 hanya bila semua gate hijau.

## 9. Sumber
- Riset: ~/workspace/makefun/rank-rebuild-research-text-2026-12-08.md §4
- RULES.txt kit fresh (kit level 157, shasum terverifikasi 2026-12-08 12:27 WIB)
- Requirements API 2026-12-08 12:26 WIB (entry_fee null, opens 02:03:47Z)
- Skill: text-entry-mastery §0/§5, bounty-rules-compliance-mastery G0–G18
