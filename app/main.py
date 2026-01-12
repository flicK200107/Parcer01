from fastapi import FastAPI, UploadFile, File, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from .worker import process_document
import os

app = FastAPI(title="NAI Apollo Real Estate Exposure Parser")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to the NAI Apollo Real Estate Exposure Parser API"}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # Save file temporarily
    os.makedirs("temp", exist_ok=True)
    file_path = f"temp/{file.filename}"
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())
    
    # Trigger async task
    task = process_document.delay(file_path)
    
    return {"message": "File uploaded and processing started", "task_id": task.id}

@app.get("/task/{task_id}")
async def get_task_status(task_id: str):
    from .worker import celery_app
    task_result = celery_app.AsyncResult(task_id)
    return {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result if task_result.ready() else None
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}
