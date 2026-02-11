from fastapi import FastAPI, UploadFile, File, HTTPException
import shutil
import os
import uuid

from pdf2image import convert_from_path
from utils.table_detector import detect_table

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/detect-table")
async def detect_table_api(file: UploadFile = File(...)):

    # Validasi format
    allowed_types = [
        "image/jpeg",
        "image/png",
        "application/pdf"
    ]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Format file tidak didukung (hanya JPG, PNG, PDF)"
        )

    # Buat nama file unik
    file_id = str(uuid.uuid4())
    file_extension = file.filename.split(".")[-1]
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}.{file_extension}")

    # Simpan file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # PDF → convert ke image dulu
    if file.content_type == "application/pdf":
        pages = convert_from_path(file_path)

        if not pages:
            raise HTTPException(400, "PDF tidak dapat dibaca")

        # Ambil halaman pertama saja
        image_path = os.path.join(UPLOAD_DIR, f"{file_id}.jpg")
        pages[0].save(image_path, "JPEG")

    else:
        image_path = file_path

    # Jalankan deteksi tabel
    has_table = detect_table(image_path)

    return {
        "success": True,
        "has_table": has_table,
        "message": "Tabel terdeteksi"
        if has_table else "Tidak ditemukan tabel"
    }
