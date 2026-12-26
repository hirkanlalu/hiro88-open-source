# Alur kerja bridge

1. **Saring bounty** — hanya entry gratis, hadiah layak, deadline cukup.
   Cek leaderboard peringkat 1–10 dulu sebelum menilai peluang.
2. **Pahami metrik** — format, batasan, dan cara grader menilai dibaca
   sebelum coding. Coder wajib menulis asumsi dan cara reproduksi.
3. **Coder membuat draft** — model coder utama dari gateway A.
4. **Reviewer menantang** — model dari gateway B mencari salah tafsir,
   edge case, dan risiko ditolak grader. Reviewer tidak diminta mengiyakan.
5. **Tes lokal memutuskan** — unit test / backtest reproducible dijalankan,
   angkanya yang menentukan, bukan persuasifnya penjelasan model.
6. **Laporan ke pemilik** — hasil, angka tes, peluang jujur, langkah submit.
7. **Submit hanya dengan persetujuan pemilik akun.** Klaim juga.

## QC gate sebelum submit

- [ ] Metrik resmi teridentifikasi
- [ ] Format file sesuai aturan
- [ ] Tes benar-benar dijalankan dan hasilnya disimpan
- [ ] Kegagalan yang diketahui dilaporkan jujur
- [ ] Tidak ada API key / claim code / token di file yang dikirim
- [ ] Script pihak ketiga yang kena security check hanya dijalankan
      setelah izin eksplisit pemilik
