# Document Extractor Service

Service untuk ekstraksi dokumen dari file PDF dan gambar menggunakan OCR (Optical Character Recognition).

## Tech Stack

- **Python**: 3.11+
- **Framework**: FastAPI
- **Dependency Management**: Poetry
- **Dependencies**:
  - FastAPI 0.128.1
  - Pandas 3.0.0
  - Requests 2.32.5

## Prerequisites

Pastikan sistem Anda sudah memiliki tools berikut:

- Python 3.11 atau lebih tinggi
- Poetry (Python dependency manager)
- Git

### Install Poetry

Jika belum memiliki Poetry, install dengan command berikut:

```bash
# macOS/Linux
curl -sSL https://install.python-poetry.org | python3 -

# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

Setelah install, restart terminal dan verifikasi instalasi:

```bash
poetry --version
```

## Setup Project

### 1. Clone Repository

```bash
git clone <repository-url>
cd document-extractor
```

### 2. Install Dependencies

Poetry akan membaca file `pyproject.toml` dan `poetry.lock` untuk menginstall semua dependencies:

```bash
poetry install
```

Command ini akan:
- Membuat virtual environment secara otomatis
- Menginstall semua dependencies yang didefinisikan
- Lock dependencies sesuai dengan `poetry.lock`

### 3. Activate Virtual Environment

```bash
poetry shell
```

Atau run command tanpa activate environment:

```bash
poetry run <command>
```

## Running the Application

### Development Mode

Jalankan server dengan auto-reload (otomatis restart saat ada perubahan file):

```bash
poetry run uvicorn api:app --reload
```

Server akan berjalan di: `http://localhost:8000`

### Production Mode

```bash
poetry run uvicorn api:app --host 0.0.0.0 --port 8000
```

### Akses API Documentation

FastAPI menyediakan interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
document-extractor/
├── api.py                  # Entry point aplikasi FastAPI
├── routers/
│   ├── router.py          # Definisi API endpoints
│   └── classes.py         # Pydantic models untuk request/response
├── helpers/
│   └── response.py        # Helper functions untuk standardisasi response
├── pyproject.toml         # Poetry configuration & dependencies
├── poetry.lock            # Locked dependencies versions
└── README.md              # Dokumentasi project
```

### Penjelasan Struktur

- **api.py**: Main application file yang menginisialisasi FastAPI app
- **routers/**: Directory untuk semua API routes, diorganisir berdasarkan domain/fitur
- **helpers/**: Utility functions dan helper modules
- **routers/classes.py**: Pydantic models untuk validasi request dan response schema
- **routers/router.py**: Definisi endpoints dan business logic

## Adding New Dependencies

### Menambah Library Baru

Untuk menambah dependency baru, gunakan Poetry:

```bash
# Menambah library untuk production
poetry add <package-name>

# Menambah library dengan versi spesifik
poetry add <package-name>@^1.0.0

# Menambah library untuk development only
poetry add --group dev <package-name>
```

**Contoh:**

```bash
# Menambah library untuk OCR
poetry add pytesseract pillow

# Menambah library untuk PDF processing
poetry add pypdf2 pdf2image

# Menambah library untuk testing (dev dependency)
poetry add --group dev pytest pytest-cov
```

### Update Dependencies

```bash
# Update semua dependencies ke versi terbaru (sesuai constraint)
poetry update

# Update specific package
poetry update <package-name>
```

### Remove Dependencies

```bash
poetry remove <package-name>
```

**PENTING**: Setelah menambah/update/remove dependencies:
1. File `pyproject.toml` dan `poetry.lock` akan otomatis diupdate
2. **Selalu commit kedua file ini** agar semua developer menggunakan versi dependencies yang sama

## Development Workflow

### 1. Membuat Fitur Baru

Ikuti struktur yang konsisten:

```python
# 1. Buat Pydantic model di routers/classes.py
from pydantic import BaseModel

class ExtractPDFRequest(BaseModel):
    file_path: str
    extract_images: bool = False

# 2. Buat endpoint di routers/router.py
from helpers.response import standard_response

@router.post(
    "/extract/pdf",
    summary="Extract text from PDF",
    description="Extract text content from PDF file",
    tags=["Extraction"]
)
async def extract_pdf(request: ExtractPDFRequest):
    # Your business logic here
    result = {"text": "extracted text"}
    return standard_response(data=result)
```

### 2. Standard Response Format

Semua API response harus menggunakan `standard_response()` helper:

```python
from helpers.response import standard_response

# Success response
return standard_response(
    code=200,
    message="success",
    data={"key": "value"}
)

# Error response
return standard_response(
    code=400,
    message="Invalid request",
    data=None
)
```

Response format:
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "key": "value"
  }
}
```

## Git Commit Guidelines

### Aturan Commit untuk Developer

Gunakan **Conventional Commits** format untuk pesan commit yang konsisten dan mudah dipahami.

#### Format Commit Message

```
<type>(<scope>): <subject>

<body>

<footer>
```

#### Types yang Digunakan

- **feat**: Menambah fitur baru
- **fix**: Bug fix
- **docs**: Perubahan dokumentasi
- **style**: Perubahan formatting, missing semicolons, dll (tidak mengubah logic)
- **refactor**: Refactoring code (tidak menambah fitur atau fix bug)
- **perf**: Perubahan yang meningkatkan performance
- **test**: Menambah atau memperbaiki tests
- **chore**: Perubahan build process, dependencies, dll
- **ci**: Perubahan CI/CD configuration

#### Contoh Commit Messages

```bash
# Menambah fitur baru
git commit -m "feat(extraction): add PDF text extraction endpoint"

# Fix bug
git commit -m "fix(router): handle empty file path in extract request"

# Update dokumentasi
git commit -m "docs(readme): add installation instructions"

# Menambah dependency
git commit -m "chore(deps): add pytesseract for OCR support"

# Refactoring
git commit -m "refactor(helpers): improve response handler error handling"

# Commit dengan body dan footer
git commit -m "feat(extraction): add image OCR support

- Implement Tesseract integration
- Add image preprocessing
- Support multiple image formats (PNG, JPG, TIFF)

Closes #123"
```

#### Scope Guidelines

Gunakan scope yang sesuai dengan area perubahan:
- `extraction`: Fitur ekstraksi dokumen
- `router`: API routes dan endpoints
- `helpers`: Helper functions
- `deps`: Dependencies management
- `config`: Configuration files
- `docs`: Documentation

#### Best Practices

1. **Commit sering dengan perubahan kecil** - Lebih baik banyak commit kecil daripada satu commit besar
2. **Subject line maksimal 50 karakter** - Jaga agar tetap singkat dan jelas
3. **Gunakan imperative mood** - "add feature" bukan "added feature"
4. **Capitalize subject line** - Mulai dengan huruf kapital
5. **Tidak perlu titik di akhir subject** - Hemat karakter
6. **Body optional** - Gunakan untuk menjelaskan "apa" dan "mengapa", bukan "bagaimana"
7. **Reference issues** - Tambahkan issue number jika ada (Closes #123, Fixes #456)

#### Branch Naming

Gunakan format: `<type>/<short-description>`

```bash
# Feature branch
git checkout -b feat/pdf-extraction

# Bugfix branch
git checkout -b fix/empty-response-handling

# Documentation branch
git checkout -b docs/api-documentation
```

### Workflow Git

```bash
# 1. Update main branch
git checkout main
git pull origin main

# 2. Buat branch baru untuk fitur/fix
git checkout -b feat/new-feature

# 3. Kerjakan perubahan dan commit secara berkala
git add .
git commit -m "feat(scope): description"

# 4. Push ke remote
git push origin feat/new-feature

# 5. Buat Pull Request di GitHub/GitLab
# 6. Setelah review dan approved, merge ke main
```

## Testing

### Running Tests

```bash
# Install testing dependencies
poetry add --group dev pytest pytest-cov

# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=.

# Run specific test file
poetry run pytest tests/test_extraction.py
```

### Writing Tests

Buat test files di directory `tests/`:

```python
# tests/test_extraction.py
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_extract_pdf():
    response = client.post(
        "/extract/pdf",
        json={"file_path": "test.pdf"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
```

## Environment Variables

Untuk konfigurasi yang berbeda per environment, gunakan `.env` file:

```bash
# .env
APP_ENV=development
API_PORT=8000
LOG_LEVEL=info
```

Load dengan python-dotenv:

```bash
poetry add python-dotenv
```

## Troubleshooting

### Issue: Poetry not found

```bash
# Tambahkan poetry ke PATH
export PATH="$HOME/.local/bin:$PATH"
```

### Issue: Virtual environment tidak aktif

```bash
# Activate manual
source $(poetry env info --path)/bin/activate

# Atau gunakan poetry shell
poetry shell
```

### Issue: Dependencies conflict

```bash
# Clear poetry cache
poetry cache clear pypi --all

# Reinstall dependencies
rm -rf poetry.lock
poetry install
```

## Contributing

1. Fork repository
2. Buat branch baru (`git checkout -b feat/amazing-feature`)
3. Commit perubahan (`git commit -m 'feat: add amazing feature'`)
4. Push ke branch (`git push origin feat/amazing-feature`)
5. Buat Pull Request

---

**Note**: Project ini masih dalam tahap development. Fitur ekstraksi dokumen akan ditambahkan secara bertahap.
