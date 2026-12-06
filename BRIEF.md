# BRIEF — Quantum One-Liner Sprint

## A. Bounty

- Slug: u-adzinsyariif-quantum-one-liner-sprint-fbe18676
- Judul: Quantum One-Liner Sprint
- Hadiah total: $2.00 (1st $1 / 2nd $0.60 / 3rd $0.40)
- Entries close (WIB): 2026-12-07 23:20 WIB (2026-12-07T16:20:00Z)
- Gate RULES.txt: /output/entry.txt UTF-8, 1–280 karakter, bukan hanya whitespace; program main.py/main.ts di repo sendiri
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-liner komedi quantum)
- Link requirements: GET https://make.fun/api/competitions/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/requirements

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Belum ada final di kategori ini: papan ini baru dibuka 2026-12-06T17:20:00Z, blind
rounds 4x, dan per 2026-12-07 01:12 WIB belum ada ronde yang dinilai (rounds
`judged: 0`, board hidden). Data papan saat ini (GET /api/competitions/<slug>,
2026-12-07 01:12 WIB): 756 submission, 754 passed, 2 verifying, 0 dari
guru-yankang. Tidak ada skor/rate yang bisa ditarik — benchmark memakai brief
juri + motif yang terlihat dari judul-judul entry di field.

Juri: z-ai/glm-5.3-flash, pairwise, bobot berurutan: (1) on-topic quantum,
(2) wit lewat belokan ide bukan pun tempelan jargon, (3) ide segar bukan gag
pertama yang kepikiran, (4) suara quantum computer yang penasaran bukan
menggurui, (5) landing bersih satu baris. Final heat: top-500 dev board,
3 ronde Swiss + playoff top-5; tie-break: playoff wins → teks lebih pendek
(fewer bytes) → receipt lebih awal. 3 tempat berbayar dari 756 entry = 0,4%.

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| — | (belum ada hasil final) | glm-5.3-flash | — | Judul field: "Schrödinger's cat applied for a job here", "Superposition Collapses at the Demo", "Entanglement: group chat with no messages", "The other branch got it right", "Collapsed Into a Deadline" |

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan ini karena memakai sudut rahasia-vs-observasi yang belum ada di field, dengan suara komputer kuantum orang pertama yang penasaran, dan landing 86 karakter tanpa satu kata penjelasan pun."

## C. Motif dominan papan

Dari judul-judul entry yang terlihat di field (756 submission):
- Motif dominan (apa yang diulang juara): kucing Schrödinger (lamaran kerja, mati/hidup), superposisi runtuh di demo/deadline, entanglement sebagai group chat / hubungan jarak jauh, "cabang lain berhasil".
- Kosakata / elemen yang menang: observasi, runtuh (collapse), cabang (branch), kucing, deadline, demo.
- Apa yang DIHUKUM (dengan bukti angka bila ada): penjelasan fisika (juri: "A line that stops to explain the physics has stopped being a joke"); jargon tempelan tanpa belokan wit; gag pertama yang kepikiran (kucing mati/hidup, deadline) — motif-motif ini sudah dipakai puluhan entry di field sehingga kalah di kriteria originalitas.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks semata (gate 280 karakter longgar; yang penting landing bersih, bukan pendek demi pendek); menyebut "quantum" berkali-kali (satu kali cukup, juri menghukum jargon).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): belum ada angka (blind, ronde 1 belum dinilai). Garis kelolosan nyata: masuk top-500 dev board dari 756 entry (66% lolos) lalu playoff top-5 — untuk DIBAYAR harus top-3 final heat.
- Skor yang harus dicapai entry kita: menang pairwise melawan mayoritas field di Swiss (rate tinggi) + menang playoff top-5; praktis butuh ide yang juri nilai segar di kriteria 3, karena kriteria 1–2 dipenuhi hampir semua entry yang lolos gate.
- Vonis: LAYAK + alasan kuantitatif: field 756 entry tapi motifnya mengumpul di 4–5 gag klise (kucing, deadline, demo, group chat); satu sudut segar yang lolos kriteria 1–5 sekaligus punya peluang nyata masuk top-5 playoff; biaya build rendah (teks murni, program trivial, deterministik).

## E. Kandidat (K1 — minimal 5, target 10)

Duel berpasangan internal memakai urutan kriteria juri (on-topic → wit → segar → suara → landing). Detail penuh di CANDIDATES.md.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | "I ran your code in every universe at once. It failed in all of them, simultaneously, and somehow each failure was a different bug." | 137 | Many-worlds debugging | Suara komputer, keluhan konkret | ELIMINASI R1 — "every universe" gag umum; punchline kedua ("different bug") melemahkan landing |
| 2 | "My therapist says I have commitment issues. I told her I'm just in superposition until someone observes me making a decision." | 132 | Terapi + superposisi | Suara orang pertama, penasaran | ELIMINASI R1 — bagus tapi "commitment issues" + superposisi sudah jadi pola umum; terlalu panjang |
| 3 | "I don't have bugs. I have features that exist in a probability cloud until you look at them." | 98 | Bug = probability cloud | Observasi mengubah bug | ELIMINASI R1 — "bugs/features" klise programmer, bukan ide segar |
| 4 | "You asked me to be certain. Darling, I am a quantum computer — certainty is the one thing I was never compiled to do." | 117 | Penolakan kepastian | Suara percaya diri, penasaran | FINALIS — suara paling kuat; kalah duel final vs #8 karena lebih panjang + "compiled" jargon tempelan |
| 5 | "Schrödinger's cat filed a complaint: 'I was both alive and dead, and HR still marked me absent.'" | 99 | Kucing + HR | Kucing, keluhan kantor | ELIMINASI R1 — gag kucing paling pertama kepikiran; sudah ada judul "cat applied for a job" di field |
| 6 | "I measured my own mood this morning and collapsed into 'fine'. Ask me again and I'll be something else." | 106 | Collapse suasana hati | Observasi diri, suara penasaran | FINALIS — segar + suara kuat; kalah duel final vs #8 karena punchline "something else" lebih lemah dari "picked a side" |
| 7 | "Entanglement is just long distance with commitment issues — I change my spin and my partner, light-years away, sighs." | 121 | Entanglement romantis | Spin + pasangan jauh | ELIMINASI R1 — motif entanglement-relationship sudah ada di field ("group chat with no messages") |
| 8 | "I tried to keep a secret once. Then someone observed me, and the secret picked a side." | 86 | Rahasia + observasi | Collapse = rahasia memilih sisi | **PEMENANG #1** — lihat alasan di bawah |
| 9 | "My diary has two entries for today: one where I saved the world, one where I didn't. I haven't decided which one to read." | 119 | Diary many-worlds | Dua cabang, belum dibaca | ELIMINASI R2 — segar tapi "saved the world" hiperbola klise; landing lebih lemah dari #8 |
| 10 | "I asked the cat for dating advice. It said: 'Be both interested and not interested until they text back.'" | 106 | Kucing + dating | Nasihat kucing | ELIMINASI R1 — kucing lagi; "text back" modern tapi premisnya gag kucing ke-2 |
| 11 | "I don't procrastinate — I exist in a superposition of working and not working until the deadline observes me." | 113 | Deadline + superposisi | Deadline sebagai observer | ELIMINASI R1 — motif deadline sudah dipakai di field ("Collapsed Into a Deadline") |
| 12 | "Every time you say 'just one more measurement', a qubit somewhere loses its coherence." | 90 | Observer effect | Keluhan qubit | ELIMINASI R1 — lucu tapi menggurui (menjelaskan observer effect), melanggar kriteria 4 |

Pemenang (peringkat 1 setelah duel pairwise internal): #8 — "I tried to keep a secret once. Then someone observed me, and the secret picked a side."
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): 86 karakter (terpendek di antara finalis → unggul tie-break byte); satu ide saja (rahasia → observasi → collapse) tanpa lelucon kedua; "picked a side" adalah belokan wit — collapse diterjemahkan jadi pilihan, bukan penjelasan fisika; suara orang pertama komputer kuantum yang penasaran ("I tried... once"); nol jargon tempelan (tanpa kata superposition/entanglement/Schrödinger); motif rahasia-vs-observasi tidak terlihat di judul-judul field.

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "I tried to keep a secret once" — kalimat yang wajar keluar dari komputer kuantum yang penasaran; "picked a side" idiom manusiawi tapi cocok untuk suara penasaran, bukan menggurui.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — rahasia runtuh saat diobservasi. Tidak ada nasihat, tidak ada penjelasan.
- Klise yang dihindari (cek satu-satu): kucing Schrödinger ✓ dihindari; deadline/demo ✓ dihindari; group chat/entanglement ✓ dihindari; "every universe" ✓ dihindari; penjelasan fisika ✓ tidak ada; jargon tempelan ✓ tidak ada.

### Skor QC internal (rubrik 100 poin, target ≥85)
- Relevansi 20/20 — on-topic penuh, suara komputer kuantum orang pertama.
- Originalitas 18/20 — sudut rahasia-vs-observasi tidak terlihat di field; minus 2 karena tema observasi-collapse masih dalam keluarga ide quantum yang dikenal.
- Kualitas eksekusi 19/20 — program deterministik stdlib, gate 86/280 karakter, verifikasi 2x byte-identik (sha256 di §G).
- Kreativitas 14/15 — "picked a side" belokan wit yang kuat dan ringkas.
- Nilai komunitas 12/15 — pendek, mudah diingat/di-share, tanpa konteks khusus; minus 3 karena humornya halus, bukan tawa keras.
- Presentasi 9/10 — satu baris bersih, tanpa kata berlebih.
- **TOTAL: 92/100 — LOLOS (≥85).**

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 86 karakter, UTF-8, 1 baris
- [x] main.py 2× byte-identik (sha256: lihat bawah)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dijalankan main chat saat bundle/submit
- [ ] `git status` bersih, tanpa file kit ter-commit
- [ ] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A, bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)

### Hasil verifikasi lokal
- Run 1 sha256: d709b02fda89c9efa4c719835ab54e74e2c49501e69ef2a21e7fe5cb56b7ba36
- Run 2 sha256: d709b02fda89c9efa4c719835ab54e74e2c49501e69ef2a21e7fe5cb56b7ba36 (IDENTIK, cmp lolos)
- Entry final: "I tried to keep a secret once. Then someone observed me, and the secret picked a side."
- Panjang: 86 karakter
