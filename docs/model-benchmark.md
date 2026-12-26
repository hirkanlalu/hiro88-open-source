# Benchmark model gratis

Model baru tidak langsung dapat peran kritis. Uji dulu dengan tugas kecil
yang sama untuk semua kandidat:

1. Coding sederhana
2. Coding sulit (mis. coin change + rekonstruksi solusi)
3. Strategi / expected value
4. Menulis kreatif satu baris

Catat untuk tiap model: benar/salah, kecepatan, stabilitas (timeout/502),
dan **kolom cost di respons API**.

## Membaca kolom cost

- `cost: 0` terverifikasi → boleh dipakai rutin.
- Tidak ada kolom cost → gratisnya **belum terbukti**, jangan jadikan
  pilihan utama, walau nama modelnya mengandung kata "free".
- `cost > 0` → berhenti, laporkan, jangan lanjutkan tanpa keputusan pemilik.

Pengalaman nyata: beberapa model berlabel flash/particle ternyata di baliknya
model lain dan tanpa kolom cost; model lain terbukti cost 0 tapi tidak stabil.
Benchmark kecil menghindarkan keduanya.
