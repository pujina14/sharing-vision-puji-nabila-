# Sharing Vision 2023 — Backend Test (FastAPI + MySQL)

## Stack
- **Framework**: FastAPI
- **Database**: MySQL (via SQLAlchemy + PyMySQL)
- **Validasi**: Pydantic v2

---

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Konfigurasi database
Edit file `.env`:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=article
```

### 3. Jalankan migration (buat tabel `posts`)
```bash
python migrate.py
```

### 4. Jalankan server
```bash
uvicorn main:app --reload
```

Server berjalan di: http://localhost:8000  
Swagger docs: http://localhost:8000/docs

---

## Endpoints

| No | URL | Method | Deskripsi |
|----|-----|--------|-----------|
| 1 | `/article/` | POST | Buat article baru |
| 2 | `/article/{limit}/{offset}` | GET | List semua article (paging) |
| 3 | `/article/{id}` | GET | Detail article by ID |
| 4 | `/article/{id}` | PUT | Update article by ID |
| 5 | `/article/{id}` | DELETE | Hapus article by ID |

---

## Validasi

| Field | Aturan |
|-------|--------|
| title | required, minimal 20 karakter |
| content | required, minimal 200 karakter |
| category | required, minimal 3 karakter |
| status | required, harus `publish` / `draft` / `thrash` |

---

## Postman
Import file `SharingVision_PostArticle.postman_collection.json` ke Postman.  
Ubah variable `base_url` jika port berbeda.
