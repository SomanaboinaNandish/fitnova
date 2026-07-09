from fastapi import APIRouter, UploadFile, File
from app.services.upload_service import save_audio

router = APIRouter()

@router.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    path = save_audio(file)

    return {
        "message": "File uploaded successfully",
        "file_path": path
    }