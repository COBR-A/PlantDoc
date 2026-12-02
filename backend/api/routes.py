from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse
import shutil, os
from model.predict import predict_image

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/predict")
async def predict(image: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, image.filename)

    # Save uploaded image
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    # 🔥 Call REAL MODEL
    result = predict_image(file_path)

    return JSONResponse(content=result)
