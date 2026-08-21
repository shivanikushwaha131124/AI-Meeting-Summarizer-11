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

### 1. Clone the repository

```bash
git clone https://github.com/shivanikushwaha131124/AI-Meeting-Summarizer-11
cd AI-Meeting-Summarizer-11
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root and add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_gemini_api_key_here` with a valid Gemini API key.

**Important:** Do not upload the `.env` file or your actual API key to GitHub.

### 6. Start the FastAPI Backend

Open **Terminal 1** and run:

```bash
.venv\Scripts\activate
uvicorn backend.main:app --reload
```

Keep this terminal running.

### 7. Start the Streamlit Application

Open a **new Terminal 2** and run:

```bash
.venv\Scripts\activate
streamlit run streamlit_app.py
```

The application will open in the browser.

## 📌 Requirements

- Python 3.10+
- Valid Google Gemini API key
- Internet connection

## 🎥 Demo Video

[Watch the Demo Video](https://drive.google.com/file/d/1xyJKpwADoOSFp-_XTBs4y5W1A88khq5_/view?usp=sharing)