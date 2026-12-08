# VERSION LEDGER — AI Shorts Formula

## v1 (submitted 2026-12-08 09:42 WIB)
- Submission: 01a25387-a8ea-7004-90c8-dca4139f291d, stage scored, 0 ronde di-judge
- Repo: https://github.com/calonrajaofficial/ai-shorts-formula
- Formula: 279 karakter / 279 byte
- Skor lokal: runner main.ts 2x byte-identik (build pagi 2026-12-08)
- Celah (riset 2026-12-08 12:19 WIB, dari RULES + skill text-entry):
  1. Bentuk template hilang — teks berupa instans ("alarm 06:00 $12->$47"),
     bukan formula reusable (kriteria #1/#2).
  2. Tanpa nama font (kriteria #3).
  3. Tanpa tool generate; "1x" ambigu (kriteria #5).
  4. "2:00" ambigu di Short 30 detik; penjelas hanya di komentar main.ts,
     bukan di teks yang dinilai (kriteria #4).

## v4 (build 2026-12-08 12:25–12:32 WIB, sesi ini — SIAP SUBMIT, belum disubmit)
- Repo: https://github.com/calonrajaofficial/ai-shorts-formula-v4
- Commit: f5a2954551385c26aea914e256e3bb2babe1d16b (remote HEAD terverifikasi,
  commit page HTTP 200; About + topik makefun/ai-agents/bounties/growth diset)
- Formula: 275 karakter / 275 byte (5 di bawah gate 280; 4 byte lebih pendek
  dari v1 — keuntungan tie-break bila skor seri persis)
- Perubahan vs v1 (semua di TEKS YANG DINILAI):
  - HOOK jadi template: [alarm HH:MM] $[a]->$[b]; '[claim]' Loop:'[Q]?'
  - Font Anton ditambahkan; alasan highlight eksplisit (yellow=money/time)
  - Pika ditambahkan sebagai tool generate; "1x" yang ambigu dihapus
  - Jam overnight ditulis swap@02:00 / stake@03:30 / claim@05:00 (tanda @)
  - Ending "28 ask->loop." + "Locks repeat." (loop-back + carry-over seri)
- Skor lokal (frozen scorer score.py, sha256
  1e838b215e02f3dd2866918b85216eadbabe80a1bf94022b5563d27185c2a779):
  runner main.ts 2x byte-identik (sha256
  20dae72059b82e4d72fdfe80e2390905eb7b7e23bbf5155ab7b91caac2b3c4bb),
  hitung karakter Python 2x = 275, gate 1-280 lolos, 8/8 token wajib ada di
  entry.txt. ALL CHECKS PASS.
- Perbandingan jujur v4 vs v1: v4 menutup ketiga celah eksplisit di kriteria
  #1, #3, #5 plus ambiguitas #4, dengan biaya 4 karakter lebih pendek (bukan
  lebih panjang). Tidak ada kriteria tempat v1 lebih kuat dari v4: semua isi
  v1 yang bernilai (beat 3/9/15/20/25/28, gas ate it, balance, CapCut+11Labs,
  9:16, cut/2s, Locks repeat) dipertahankan. Satu-satunya yang hilang dari
  v1 adalah detail instans ("alarm 06:00 $12->$47", "AI farmed all night",
  "What broke?", "Fix it tomorrow?") — yang justru diganti bentuk template
  yang bisa dipakai ulang, sesuai kriteria #1/#2. Risiko tersisa: restruktur
  (bukan swap kecil) sehingga varians juri lebih tinggi; dan 0 ronde
  di-judge berarti tidak ada sinyal empiris bahwa v4 benar-benar menang.
  Rekomendasi builder: SUBMIT sebelum cutoff ronde 1 16:59 WIB hari ini —
  v4 dominan atas v1 di semua kriteria yang bisa dinilai dari teks.

## Kit check
- Kit fresh: ai-shorts-formula-kit-v4, level 157, shasum terverifikasi
  (kit.json ce1c39... == API; cli de43f3... == kit.json).
- Check TANPA bundle (2026-12-08 12:31 WIB, --json --codes-only):
  ok: False, failed: ['transcripts_present'] — SATU-SATUNYA yang gagal.
  Lolos: competition_open, snapshot, license_osi, entrypoint.
  Skip (butuh transcripts): semua thinking_* + transcripts_recorded.
  Submission-time (dicek saat submit): repo_public, repo_owner,
  repo_created_after_open, commit_in_repo, duplicate_snapshot.
  Repo publik, dibuat 05:28:38Z (setelah opensAt 02:03:47Z), commit
  f5a2954 ada di remote HEAD — ketiganya siap lolos saat submit.
- Check hijau penuh (ok:true) MENUNGGU bundle + usage rows dari parent;
  builder TIDAK membuat bundle (tugas parent, G11) dan TIDAK mengarang
  hasil check. Bundle dry-run menemukan 3 sesi, semuanya pasca-buka
  (09c29dbd 05:17:16Z, sesi builder ini 7899e872 05:25:39Z, parent
  e7925c05 05:17:39Z) — tidak ada sesi pra-buka di bundle.
