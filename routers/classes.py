from fastapi import APIRouter, UploadFile, File, HTTPException
import os, shutil

from utils.table_detector import detect_table
from helpers.response import standard_response

router = APIRouter(prefix="/document", tags=["Document"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/detect-table")
async def detect_table_endpoint(file: UploadFile = File(...)):
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(400, "Format file tidak didukung")

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    has_table = detect_table(file_path)

    return standard_response(
        success=True,
        message="Tabel terdeteksi" if has_table else "Tidak ada tabel",
        data={"has_table": has_table}
    )
