import os
import tempfile

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

from backend.audio_processor import transcribe_audio
from backend.summarizer import summarize_meeting


app = FastAPI(
    title="Meeting Summarizer API",
    description="API for meeting transcription and action-oriented summaries",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Meeting Summarizer API is running"
    }


@app.post("/summarize")
async def summarize(file: UploadFile = File(...)):

    # Create temporary audio file
    suffix = os.path.splitext(file.filename)[1] or ".wav"

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp:
        content = await file.read()
        temp.write(content)
        temp_path = temp.name

    try:
        # Step 1: Audio → Transcript
        transcript = transcribe_audio(temp_path)

        # Step 2: Transcript → Summary
        summary = summarize_meeting(transcript)

        return JSONResponse({
            "filename": file.filename,
            "transcript": transcript,
            "summary": summary
        })

    finally:
        # Delete temporary file
        if os.path.exists(temp_path):
            os.remove(temp_path)