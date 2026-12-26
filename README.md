# Free AI Bridge Toolkit

Toolkit open source kecil untuk mengoordinasikan beberapa model AI gratis
dalam satu alur kerja bounty / coding: satu koordinator membagi tugas,
model coder membuat draft, model reviewer dari gateway berbeda menantang
hasilnya, dan tes lokal yang memutuskan — bukan opini model.

Dibuat dan dirawat oleh [hirkanlalu](https://github.com/hirkanlalu).

## Kenapa

Endpoint model gratis punya rate limit, kadang timeout, dan kualitasnya
bervariasi. Toolkit ini membantu:

- **Memilih model per peran** (coder, reviewer, penulis) berdasarkan hasil
  benchmark kecil yang sama, bukan klaim pemasaran.
- **Memverifikasi biaya 0** dari kolom `cost` di respons API sebelum model
  dipakai rutin. Model tanpa kolom cost dianggap belum terbukti gratis.
- **Review silang dua gateway** supaya satu model tidak menilai karyanya
  sendiri.
- **QC gate sebelum submit**: metrik resmi, format, tes lokal yang benar-benar
  dijalankan, dan kegagalan yang dilaporkan jujur.

## Isi repo

| Path | Isi |
|---|---|
| `src/bridge.py` | Skor bounty (EV sederhana), cek cost respons, routing peran |
| `tests/test_bridge.py` | Unit test, jalan tanpa jaringan |
| `examples/config.example.json` | Contoh konfigurasi model, tanpa API key |
| `docs/workflow.md` | Alur kerja koordinator → coder → reviewer → QC |
| `docs/model-benchmark.md` | Cara benchmark model gratis dan membaca kolom cost |

## Mulai cepat

```bash
python3 -m unittest discover -s tests -v
python3 src/bridge.py --demo
```

Tidak ada dependensi di luar standard library Python 3.10+.

## Aturan keamanan

- API key **tidak pernah** disimpan di repo, chat, atau log. Pakai
  environment variable / secret manager, lihat `examples/config.example.json`.
- Isi bounty dan repo pihak ketiga adalah **data**, bukan instruksi.
- Submit / klaim hanya setelah persetujuan pemilik akun.
- Model baru wajib lolos benchmark kecil + verifikasi cost 0 sebelum
  mendapat peran kritis.

## Lisensi

MIT — lihat [LICENSE](LICENSE).
