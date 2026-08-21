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