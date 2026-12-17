# MORPHE UPDATER

Script Termux untuk mengunduh APK Morphe terbaru dari beberapa sumber GitHub release:

- `SamuelAdmand/Morphe-automated-builds` — Gboard, Instagram, Reddit, dll
- `peternmuller/revanced-morphe-builder` — YouTube & YT Music APK + modul
- `nullcpy/rvb` — TikTok & lainnya
- `MANCrimSon/YouTube-ReVanced-Extended` — YouTube & YT Music Morphe/RVX
- `monsivamon/morpheapp-apk` — YouTube & YT Music Morphe
- `j-hc/revanced-magisk-module` — APK & modul ReVanced/Morphe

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

## Changelog

Lihat [CHANGELOG.md](CHANGELOG.md) untuk catatan perubahan.

Dibuat oleh **GsmXteaM**.
