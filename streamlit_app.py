import streamlit as st
import requests

st.set_page_config(
    page_title="Meeting Summarizer",
    page_icon="🎙️",
    layout="wide"
)

st.title("🎙️ Meeting Summarizer")
st.write(
    "Upload a meeting recording and get a transcript, summary, "
    "key decisions and action items."
)

uploaded_file = st.file_uploader(
    "Upload Meeting Audio",
    type=["wav", "mp3", "m4a", "mp4"]
)

if uploaded_file is not None:

    st.audio(uploaded_file)

    if st.button("✨ Summarize Meeting", type="primary"):

        with st.spinner("Processing meeting... Please wait."):

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/summarize",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type
                        )
                    },
                    timeout=600
                )

                if response.status_code == 200:

                    result = response.json()

                    st.success("Meeting processed successfully! ✅")

                    # -------------------------
                    # TRANSCRIPT
                    # -------------------------
                    st.subheader("📝 Transcript")

                    st.text_area(
                        "Meeting Transcript",
                        result["transcript"],
                        height=300
                    )

                    # -------------------------
                    # AI SUMMARY
                    # -------------------------
                    st.subheader("📋 AI Summary")

                    st.markdown(result["summary"])

                    # -------------------------
                    # DOWNLOAD REPORT
                    # -------------------------
                    report = (
                        "MEETING SUMMARIZER REPORT\n"
                        "====================================\n\n"
                        f"FILE: {result.get('filename', uploaded_file.name)}\n\n"
                        "TRANSCRIPT\n"
                        "------------------------------------\n\n"
                        f"{result['transcript']}\n\n"
                        "AI SUMMARY\n"
                        "------------------------------------\n\n"
                        f"{result['summary']}\n"
                    )

                    st.download_button(
                        label="⬇️ Download Meeting Report",
                        data=report,
                        file_name="meeting_report.txt",
                        mime="text/plain"
                    )

                else:
                    st.error(
                        f"Server error: {response.status_code}\n\n"
                        f"{response.text}"
                    )

            except requests.exceptions.ConnectionError:
                st.error(
                    "Backend is not running. "
                    "Please start the FastAPI server first."
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")