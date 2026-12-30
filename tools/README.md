# Cara mengubah gambar profil

Semua gambar di `assets/` dibuat oleh skrip di folder ini. Teksnya disimpan sebagai garis, jadi ubah skripnya, bukan file SVG-nya.

| Yang mau diubah | File |
| --- | --- |
| Banner, peran, status magang, teks cincin | `hero.py` |
| Kartu project, stack, tombol | `cards.py` |
| Grafik kontribusi (otomatis setiap hari) | `activity.py` |
| Foto dan tekstur planet | `raster.py` |

```bash
pip install fonttools
python tools/hero.py
python tools/cards.py
```

`raster.py` juga memerlukan `pillow` dan `numpy`, dan hanya perlu dijalankan kalau fotonya diganti (`img/portrait-source.png`).

Font: Geist, Geist Mono, dan Instrument Serif, berlisensi SIL Open Font License (lihat `fonts/`).
