from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
import shutil
import os

from app.dependencies import get_current_user
from app.services.analysis_service import analyze_audio
from app.services.database_service import (
    save_analysis,
    get_all_analysis,
    get_analysis,
    delete_analysis,
)

router = APIRouter(
    prefix="/api",
    tags=["Sales Analysis"],
)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = analyze_audio(file_path)

    analysis_id = save_analysis(
        current_user["email"],
        file_path,
        result["conversation"],
        result["analysis"],
    )

    return {
        "analysis_id": analysis_id,
        "conversation": result["conversation"],
        "analysis": result["analysis"],
    }


@router.get("/history")
def history(
    current_user=Depends(get_current_user),
):

    return get_all_analysis(
        current_user["email"]
    )


@router.get("/analysis/{analysis_id}")
def single_analysis(
    analysis_id: str,
    current_user=Depends(get_current_user),
):

    analysis = get_analysis(
        analysis_id,
        current_user["email"]
    )

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found",
        )

    return analysis


@router.delete("/analysis/{analysis_id}")
def remove_analysis(
    analysis_id: str,
    current_user=Depends(get_current_user),
):

    deleted = delete_analysis(
        analysis_id,
        current_user["email"]
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found",
        )

    return {
        "message": "Analysis deleted successfully"
    }


@router.get("/test-auth")
def test_auth(
    current_user=Depends(get_current_user),
):
    return {
        "message": "Authentication works",
        "user": current_user,
    }