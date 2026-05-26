# File Manager - Minimal Instruksi

Struktur file:

- app/app.py
- requirements.txt
- Dockerfile
- docker-compose.yml

Langkah singkat untuk menjalankan (lokal):

1. Jalankan semua layanan (MinIO + aplikasi) dengan:

```bash
docker-compose up --build
```

2. Buka MinIO Console di http://localhost:9001 dan buat bucket bernama `uploads` (atau biarkan aplikasi membuatnya otomatis).

3. Upload file via curl:

```bash
curl -X POST -F "file=@/path/to/file" http://localhost:5000/upload
```

4. Lihat daftar file di: http://localhost:5000/files

Docker Hub (ringkas):

1. Build image manual (optional):

```bash
docker build -t YOUR_DOCKERHUB_USER/file-manager:latest .
```

2. Login & push:

```bash
docker login
docker push YOUR_DOCKERHUB_USER/file-manager:latest
```
