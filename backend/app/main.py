from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.upload import router as upload_router
from app.routers.analysis_router import router as analysis_router
from app.routers.auth_router import router as auth_router
from app.routers.feedback_router import router as feedback_router

app = FastAPI(
    title="FitNova AI Sales Intelligence",
    version="1.0.0",
    description="AI-powered sales call analysis system"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",

        # Replace this with your Vercel URL after deployment
        "https://fitnova.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(upload_router)
app.include_router(analysis_router)
app.include_router(auth_router)
app.include_router(feedback_router)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "FitNova Backend Running 🚀"
    }