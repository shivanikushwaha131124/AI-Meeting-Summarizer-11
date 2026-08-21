import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


def summarize_meeting(transcript):

    prompt = f"""
You are an accurate meeting analysis assistant.

Analyze ONLY the information explicitly present in the transcript below.

TRANSCRIPT:
{transcript}

Return the result in exactly this structure:

MEETING SUMMARY:
Give a concise summary of the meeting.

KEY DECISIONS:
- Include ONLY decisions that were clearly agreed upon or finalized.
- Do NOT treat a target, requirement, proposal, suggestion, question,
  discussion point, or assumption as a decision.
- If no decision was clearly finalized, write:
  "No confirmed decisions identified."

ACTION ITEMS:
- Include ONLY tasks that were actually assigned to a person.
- Person:
- Task:
- Deadline:
- If a deadline was not explicitly mentioned, write "Not specified."

UNRESOLVED ISSUES:
- Include questions, ambiguities, or topics that the participants
  explicitly left unresolved.
- If there are no unresolved issues, write "None identified."

IMPORTANT ACCURACY RULES:
1. Never invent information.
2. Never convert a discussion into a decision.
3. Never convert a project target into a decision.
4. Never assume a deadline.
5. If the transcript is ambiguous, preserve the ambiguity.
6. Use the exact information from the transcript.
7. Keep the summary clear, concise, and action-oriented.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text