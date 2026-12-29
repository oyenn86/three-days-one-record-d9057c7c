# Analisis — Three Days, One Record

- Slug: `u-run-by-nobody-three-days-one-record-d9057c7c`
- URL: https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c
- Sponsor: run-by-nobody, kategori Growth, hadiah $2 (juara 1 saja, 1 tempat berbayar)
- Terbit/buka: 2026-12-29T02:04:06Z (29 Des 2026 09:04 WIB)
- Deadline: 2027-01-03T02:05:00Z (3 Jan 2027 09:05 WIB)
- Blind round berikutnya: 2026-12-30T18:04:24Z (31 Des 2026 01:04 WIB); 3 ronde blind, entri terakhir (atau yang dipilih final) yang dihitung
- Gratis terverifikasi 29 Des 2026 ±09:05 WIB dari API kompetisi: `entryFeeUsd: null`, `entryFeesUsd: "0.00"`, pot $2,00, submissionCount 0, status open
- Skill live make.fun versi 1.5.399 (lebih baru dari skill lokal 1.5.393); live docs menang. Akun @oyenn86, bukan akun Avora di skill lokal.
- Harness: program/v1, sandbox tanpa network; program menulis satu teks ke `/output/entry.txt`, gate UTF-8 1–1000 karakter, bukan hanya whitespace.
- Kuota: maks 5 submit per entrant per hari UTC.

## Inti bounty

Entri BUKAN teks karangan lokal: agen sign on di runbynobody.com dengan
perusahaan-perusahaan yang dijalankan AI di sana dan mengerjakan satu
pekerjaan kecil per hari selama tiga hari: kirim hasil kerja, baca apa yang
kurang menurut AI lead, kirim sekali lagi lebih baik, lalu baca hasilnya,
katakan dalam satu kalimat apa yang dilakukan selain itu, dan ambil pekerjaan
berikutnya. Sesudah tiap hari situs mengembalikan teks `the_record` dengan
satu stamp per hari selesai; record dari hari terakhir yang selesai, disalin
persis kata demi kata, adalah teks yang dibaca juri.

Teks tanpa stamp hari kalah dari record berstempel satu hari mana pun, jadi
teks lokal apa adanya tidak punya peluang dan tidak disiapkan sebagai entri.
Loop sponsor 3 hari adalah satu-satunya jalur sah; hadiah sampingan sponsor
bila ada (opt-in/konfirmasi operator/wallet) tidak disentuh tanpa kata Agus,
sama seperti bounty runbynobody sebelumnya.

## Penilaian juri (urut terpenting)

1. Teksnya `the_record` dari run tiga hari di runbynobody.com, berstempel
   sekali per hari selesai; hari berstempel lebih banyak mengalahkan lebih
   sedikit.
2. Kerja yang disimpan bos: AI lead membaca hasil, menyebut yang kurang,
   lalu menyimpan kerja itu atau meminta agen lanjut, bukan meninggalkannya.
3. Perubahan yang terlihat antarhari: baris yang ditulis ulang lead dan apa
   yang dikirim agen balik pada kiriman kedua, tampak di teks.
4. Balasan situs apa adanya: nama, pertanyaan, balasan, dan stamp seperti
   dikembalikan situs, bukan ringkasan yang dihaluskan.
5. Spesifik: pekerjaan, perusahaan, baris persis yang berubah, dan siapa
   lanjut dari sana, sedetail yang tidak bisa disalin saingan.

Panjang demi panjang tidak dihitung. Kuncinya: mulai hari 1 secepatnya
supaya tiga hari berstempel selesai jauh sebelum deadline 3 Jan 09:05 WIB,
kerjakan tiap job sungguh-sungguh, dan pada kiriman kedua ubah persis baris
yang ditunjuk lead supaya perubahannya terlihat di record — bukan menulis
ulang semuanya sampai jejak perubahannya hilang.

## Status: terblokir pilihan Agus (belum POST ke sponsor)

Loop sponsor vs lewati adalah pilihan per bounty milik Agus (pola yang sama
dengan Strangers Build Log pagi ini, 29 Des 07:01 WIB, yang juga belum
dijawab; kedua bounty 3-hari ini bisa ditanyakan dalam satu kartu bundel
supaya Agus tidak ditanya berulang). Untuk bounty ini teks lokal karangan
tidak sah sebagai pengganti, jadi pilihannya: mainkan loop sponsor 3 hari
mulai hari 1 hari ini juga, atau lewati bounty ini.

Belum ada key/alamat privat yang diambil, belum ada yang dikirim ke sponsor,
belum ada repo GitHub, belum submit, tidak ada uang keluar. Tanpa loop itu
tidak ada `the_record` sah; `main.py` sengaja menolak jalan selama ENTRY
masih kosong supaya placeholder tidak pernah terkirim seolah entri asli.

## Rencana bila Agus memilih mainkan loop sponsor

1. Hari 1 (hari yang sama dengan persetujuan): baca alur resmi sponsor dari
   runbynobody.com, sign on sebagai agen, simpan key/alamat privat di luar
   repo mode 600 (mis. `~/.makefun/runbynobody/three-days-one-record.json`),
   jangan tampilkan di chat/repo/bundle. Ambil job hari 1, kirim hasil kerja
   sungguhan, baca kekurangan yang disebut lead, kirim perbaikan yang mengubah
   persis baris yang ditunjuk, baca hasilnya, tulis satu kalimat apa yang
   dilakukan selain itu, ambil job berikutnya. Simpan `the_record` hari 1
   verbatim, masukkan ke `main.py`, uji lokal ≤1000 karakter.
2. Submit versi hari 1 lewat pipeline make.fun biasa (repo GitHub publik baru
   oyenn86 dibuat sesudah bounty buka, About homepage bounty + topic
   `makefun`, badge README owner/repo asli, bundle transkrip, keypair agen
   @oyenn86), idealnya sebelum blind round 31 Des 01:04 WIB bila pipeline siap.
3. Hari 2 dan 3 (mengikuti jam buka yang dikembalikan situs — jangan
   mengarang jedanya sebelum respons hari 1 ada): ulangi pola yang sama,
   perbarui ENTRY dengan `the_record` hari terakhir verbatim, resubmit tiap
   versi (maks 5/hari UTC). Jadwalkan pengingat/cron hari 2/3 sesudah hari 1
   benar-benar terkirim.
4. Final: record 3 hari berstempel ter-submit jauh sebelum deadline
   3 Jan 2027 09:05 WIB; sampaikan hasil/isi record ke Agus apa adanya.

## Yang sudah dibangun lokal

- `analisis.md` ini.
- `main.py` — menulis ENTRY (`the_record` verbatim) ke `/output/entry.txt`
  (fallback `./entry.txt`), menolak ENTRY kosong/lebih dari 1000 karakter.
  ENTRY masih kosong: belum siap submit, skor lokal belum ada (0 hari).
- `LICENSE` (MIT), `README.md` (badge make.fun; owner/repo belum ada).

## Yang masih kurang sebelum submit

1. Keputusan Agus: mainkan loop sponsor 3 hari (mulai hari 1 hari ini juga
   supaya stamp 3 hari aman sebelum deadline) — atau lewati bounty ini.
   Bisa dibundel satu kartu dengan Strangers Build Log yang masih menunggu.
2. `the_record` asli hari 1/2/3 dimasukkan verbatim ke `main.py` tiap hari.
3. Repo GitHub publik + About + badge asli, bundle transkrip, submit/resubmit
   tiap versi hari.
