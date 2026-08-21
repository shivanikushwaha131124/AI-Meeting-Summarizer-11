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
    Upload meeting audio to Gemini and generate a speaker-wise transcript.
    """

    audio_file = client.files.upload(file=audio_path)

    prompt = """
    Transcribe this meeting audio accurately and completely.

    IMPORTANT SPEAKER FORMATTING RULES:

    1. Identify every distinct speaker in the meeting.
    2. Label speakers consistently as Speaker 1, Speaker 2, Speaker 3,
       Speaker 4, etc.
    3. EVERY time the speaker changes, start a NEW line.
    4. Do NOT combine speech from different speakers into one paragraph.
    5. Keep each speaker's speech under their own label.
    6. If the speaker's actual name is clearly stated in the meeting,
       you may use the name, for example:
       "Laura:" or "David:"
    7. If the name is not clearly known, use Speaker 1, Speaker 2, etc.
    8. Do not guess speaker names.
    9. Preserve the complete conversation.
    10. Do not summarize, shorten, or remove relevant speech.
    11. Do not add information that is not present in the audio.

    REQUIRED OUTPUT FORMAT:

    Speaker 1: [what Speaker 1 says]

    Speaker 2: [what Speaker 2 says]

    Speaker 1: [next statement by Speaker 1]

    Speaker 3: [what Speaker 3 says]

    Continue this format for the entire meeting.

    Return ONLY the transcript.
    """

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=[audio_file, prompt]
    )

    return response.text