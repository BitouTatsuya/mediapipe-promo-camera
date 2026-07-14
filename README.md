# MediaPipe Promo Camera

Project ini merupakan aplikasi berbasis Python yang menggunakan **MediaPipe Hands** dan **OpenCV** untuk mendeteksi gesture tangan **Peace (✌️)**.

Ketika gesture Peace terdeteksi, kamera akan:

- Melakukan efek blur pada tampilan webcam.
- Menampilkan pesan promosi:
  - AYOO DAFTAR
  - ILMU KOMPUTER UNPAK

---

## Library yang digunakan

- Python
- OpenCV
- MediaPipe
- Pillow (PIL)
- NumPy

---

## Cara Menjalankan

### 1. Clone repository

```bash
git clone https://github.com/USERNAME/mediapipe-promo-camera.git
```

### 2. Masuk ke folder project

```bash
cd mediapipe-promo-camera
```

### 3. Buat Virtual Environment

```bash
python -m venv venv
```

### 4. Aktifkan Virtual Environment

Windows (PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

Windows (CMD)

```cmd
venv\Scripts\activate
```

### 5. Install dependency

```bash
pip install -r requirements.txt
```

### 6. Jalankan program

```bash
python main.py
```

---

## Cara Menggunakan

1. Jalankan program.
2. Arahkan tangan ke webcam.
3. Lakukan gesture Peace (✌️).
4. Efek blur dan promosi akan muncul.

---

## Dibuat Menggunakan

- Python
- MediaPipe
- OpenCV