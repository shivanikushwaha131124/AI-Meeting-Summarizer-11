# 🎙️ Meeting Summarizer

An AI-powered Meeting Summarizer that converts meeting audio into a speaker-wise transcript and generates an action-oriented summary using Google Gemini.

## 🎯 Objective

The objective of this project is to automatically process meeting recordings and extract useful information such as:

- Meeting transcript
- Meeting summary
- Key decisions
- Action items
- Deadlines
- Unresolved issues

## ✨ Features

- 🎙️ Upload meeting audio files
- 📝 Automatic speech-to-text transcription
- 👥 Speaker-wise transcript
- 🤖 AI-powered meeting summarization
- 📌 Key decision extraction
- ✅ Action item identification
- ⏰ Deadline extraction
- ⚠️ Unresolved issue identification
- 📄 Downloadable meeting report
- 🌐 Simple Streamlit web interface
- ⚡ FastAPI backend for processing

## 🏗️ System Architecture

```text
Meeting Audio
      ↓
Streamlit Frontend
      ↓
FastAPI Backend
      ↓
Audio Transcription
      ↓
Speaker-wise Transcript
      ↓
Google Gemini
      ↓
LLM-based Summarization
      ↓
Summary + Decisions + Action Items + Unresolved Issues
      ↓
Downloadable Report 
```

## 🛠️ Technologies Used
Python
Streamlit
FastAPI
Google Gemini API
Google GenAI SDK
python-dotenv

## 📂 Project Structure
```text
Meeting-Summarizer/
│
├── backend/
│   ├── audio_processor.py
│   ├── main.py
│   ├── summarizer.py
│   └── transcription.py
│
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```
## ⚙️ Setup & Installation
1. Clone the repository
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Meeting-Summarizer
2. Create a virtual environment
python -m venv .venv
3. Activate the virtual environment

Windows:

.venv\Scripts\activate
4. Install dependencies
pip install -r requirements.txt
5. Configure Gemini API Key

Create a .env file in the project root and add:

GEMINI_API_KEY=your_gemini_api_key_here

Replace your_gemini_api_key_here with a valid Gemini API key.

Important: Do not upload the .env file or your actual API key to GitHub.

6. Start the FastAPI Backend
uvicorn backend.main:app --reload
7. Start the Streamlit Application

Open a new terminal and run:

.venv\Scripts\activate
streamlit run streamlit_app.py

The application will open in the browser.

## 📌 Requirements
- Python 3.10+
- Valid Google Gemini API key
- Internet connection