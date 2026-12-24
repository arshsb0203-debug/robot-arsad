# Robot PID

Monorepo proyek robot dengan pengendali PID kecepatan motor DC.
Kode PID diuji pada model motor orde satu dalam simulasi, belum pada motor asli.

## Struktur

| Folder | Isi |
|---|---|
| `hardware/` | Skematik, BOM, tautan CAD |
| `firmware/` | Low level control (STM32/ESP32) |
| `ros2_ws/src/robot_description/` | URDF dan mesh |
| `ros2_ws/src/robot_control/` | Pengendali PID, simulasi, unit test |
| `ros2_ws/src/robot_navigation/` | Nav2 dan SLAM |
| `ros2_ws/src/robot_perception/` | Deteksi objek dan AI |
| `docker/` | Lingkungan build |
| `docs/` | Arsitektur dan panduan |

Pada tahap ini hanya `robot_control` yang berisi kode.

## Menjalankan

Butuh Python 3.9 atau lebih baru, tanpa pustaka tambahan.

```bash
cd ros2_ws/src/robot_control
python simulate.py          # respon step motor
python -m unittest -v       # unit test
```

## Aturan kontribusi

- Format commit: `tipe(lingkup): deskripsi` (Conventional Commits).
- Perubahan masuk ke `main` lewat Pull Request yang sudah ditinjau.
