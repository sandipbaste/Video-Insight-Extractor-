
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from utils.extract_audio import extract_audio
from utils.transcribe import transcribe_audio
from utils.gemini_query import query_gemini
import os
import uuid
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow requests from any origin
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
async def root():
    return {"message": "Hello, FastAPI is running!"}

@app.post("/process/")
async def process_video(file: UploadFile = File(...), question: Optional[str] = Form(None)):
    try:
        # Save uploaded file
        video_id = str(uuid.uuid4())
        input_video_path = os.path.join(UPLOAD_DIR, f"{video_id}_{file.filename}")

        with open(input_video_path, "wb") as out_file:
            while chunk := await file.read(100 * 1024 * 1024):
                out_file.write(chunk)

        output_audio_path = os.path.join(UPLOAD_DIR, f"{video_id}.wav")
        result = extract_audio(input_video=input_video_path, output_audio=output_audio_path)

        if not result["success"]:
            raise HTTPException(status_code=400, detail=result["message"])

        # Transcribe full audio
        transcript = transcribe_audio(output_audio_path)

        # Query Gemini with prompt
        answer = query_gemini(transcript, question)

        return {
            "question": question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
