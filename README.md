# MORPHE UPDATER

Script Termux untuk mengunduh APK Morphe terbaru dari beberapa sumber GitHub release:

- `SamuelAdmand/Morphe-automated-builds` — Gboard, Instagram, Reddit, dll
- `peternmuller/revanced-morphe-builder` — YouTube & YT Music APK + modul
- `nullcpy/rvb` — TikTok & lainnya

## Fitur
- Cek update otomatis dari GitHub API, cache lokal supaya tidak unduh ulang
- Unduh cepat aria2c 16 koneksi, fallback requests
- Verifikasi SHA256 terhadap digest resmi GitHub
- Token GitHub opsional untuk mode PRIVATE / rate limit lebih besar
- UI Rich 8 bahasa, tema ice cream acak
- Enter kosong = refresh banner
- Ketik `donate` untuk mendukung pembuatnya

## Cara pakai
```bash
git clone https://github.com/GsmXteaM77/Morphe-Updater
cd Morphe-Updater
python Morphe_Updater.py
```

APK hasil unduhan tersimpan di folder `Morphe Downloads/`.

Dibuat oleh **GsmXteaM**.
