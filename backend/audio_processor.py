import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


def transcribe_audio(audio_path):
    """
    Upload meeting audio to Gemini and generate a transcript.
    """

    audio_file = client.files.upload(file=audio_path)

    prompt = """
    Transcribe this meeting audio accurately.

    Requirements:
    1. Write the complete transcript.
    2. Preserve the meaning of what each speaker says.
    3. If different speakers can be distinguished, label them as Speaker 1,
       Speaker 2, etc.
    4. Do not summarize.
    5. Do not add information that is not present in the audio.

    Return only the transcript.
    """

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=[audio_file, prompt]
    )

    return response.text