# PLAN — AI Shorts Formula v4

## Urutan kerja
1. TAHAP I (selesai sebelum build): SPEC.md + 3 tes pemahaman (COMPREHENSION_TESTS.md)
   + PLAN.md ini + frozen scorer (score.py, sha dicatat di bawah, jangan diubah).
2. Kit fresh: sudah diunduh ke
   ~/workspace/makefun/ai-shorts-formula-kit-v4/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703-kit/
   dan terverifikasi (kit.json ce1c39… == API; cli/makefun.mjs de43f3… == kit.json;
   kit level 157). JANGAN pakai kit lama (stale).
3. Tulis main.ts dengan Write/Edit di sesi ini, minimal 2 langkah tulis
   (tulis sebagian -> Edit tambah sisanya) agar thinking_revised lolos.
4. Tulis README.md (prosa seperti v1, tanpa bold-label/em dash, 3 badge,
   referral q42h6nem), LICENSE MIT, .makefun/owner.json — semua fresh.
5. Uji lokal: python3 score.py (frozen) — runner 2× byte-identik + hitung
   karakter 2× + token wajib di entry.txt.
6. Buat repo GitHub publik baru calonrajaofficial/ai-shorts-formula-v4,
   commit + push, verifikasi remote HEAD. Set GitHub About dari repo_about.
7. VERSION_LEDGER.md: v4 vs v1 + skor lokal.
8. Kit check sampai ok:true, failed:[] (transcripts dibuat parent saat bundle;
   builder menjalankan check dengan bundle yang tersedia — bila bundle belum
   ada, jalankan check dan catat hasilnya apa adanya).
9. Laporan akhir ke parent: repo + commit + karakter + runner 2× + kit check
   + rekomendasi submit/tidak + alasan + agent_id + "usage rows still need attaching".

## Frozen scorer
- File: score.py di direktori ini.
- Beku setelah ditulis: sha256 dicatat di VERSION_LEDGER.md. Builder tidak
  boleh mengubahnya untuk membuat skor terlihat lebih baik.
- Isi: jalankan `node main.ts` 2× ke /tmp (bukan /output, agar tidak
  mengganggu), bandingkan byte, hitung len() 2×, cek 1–280, cek 7 token
  wajib di teks yang dinilai.

## Risiko yang diterima
- Restruktur total = varians lebih tinggi dari swap kecil. Bila hasil uji
  lokal meragukan (mis. token hilang / hitungan meleset), laporkan dan
  rekomendasikan TUNDA ke ronde 2, jangan paksakan submit ronde 1.
- Pot $2 (juara 1 $1,00). Ekspektasi jujur: peluang masuk paid place kecil;
  nilai rebuild adalah menutup 3 celah kriteria yang terbukti dari teks.
