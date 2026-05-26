# README.md

# 🇰🇭 Advanced Khmer TTS (Text-to-Speech)

A highly robust, production-ready Streamlit application that converts long-form Khmer text into natural, human-like speech. Built using Microsoft Edge's Neural TTS API with a custom audio-processing engine to handle high-capacity requirements (5,000+ words).

Designed explicitly for personal batch-job processing, optimized for Apple Silicon (M1), and heavily secured for local deployment.

## ✨ Features

-   **Neural Human Voices:** Access to high-quality Khmer voices (`km-KH-SreymomNeural` and `km-KH-PisethNeural`).
    
-   **Massive File Support:** Safely process massive texts (>5,000 words) using standard punctuation chunking without triggering API timeouts.
    
-   **Human Emotion & Pacing Tags:**
    
    -   Add custom pauses: `[pause:1.5s]`
        
    -   Inject custom sound effects: `[laugh]`, `[cry]`, `[sigh]`
        
-   **Selectable Bitrate:** Render the final stitched audio file ranging from standard (128 kbps) to studio (320 kbps).
    
-   **Security Hardened:** Path Traversal and DoS RAM protection built-in, preventing crashes from malformed tags.
    

* * *

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed on your machine:

-   **Python 3.8+** (Tested on Python 3.10)
    
-   **FFmpeg** (Required by PyDub for audio merging and bitrate conversion)
    

**To install FFmpeg on macOS (M1/M2/Intel):**

```bash
brew install ffmpeg
```

* * *

## 🚀 Installation & Setup

1.  **Clone the repository:**
    

```bash
git clone https://github.com/YOUR_USERNAME/khmer-tts-pro.git
cd khmer-tts-pro
```

2.  **Create and activate a virtual environment:**
    

```bash
python3 -m venv venv
source venv/bin/activate
```

3.  **Install the required Python packages:**
    

```bash
pip install -r requirements.txt
```

4.  **Prepare the Assets folder:**  
    Create an `assets` folder inside the root directory and place your `.mp3` sound effects matching your text tags (e.g., `laugh.mp3`).
    

```bash
mkdir assets
# Add assets/laugh.mp3, assets/sigh.mp3, etc.
```

* * *

## 💻 Usage

Run the standard Streamlit command to launch the web interface locally:

```bash
streamlit run app.py
```

The application will open automatically in your browser at `http://localhost:8501`.

-   You can either paste text directly or upload a large `.txt` file.
    
-   Use tags in your text to make it sound human: `សួស្តី [pause:1s] តើអ្នកសុខសប្បាយទេ? [laugh]`
    

* * *

## 🔒 Security & Deployment Notes

If you plan to host this application outside of your local network:

1.  **Authentication:** The current codebase is meant strictly for local/personal use. If exposing via Docker/VPS, implement `streamlit-authenticator` to prevent API abuse.
    
2.  **File Size Limits:** Edit the `.streamlit/config.toml` file to enforce maximum document upload sizes.
    
3.  **Data Privacy:** This application routes text securely over WSS to **Microsoft Azure's Edge TTS Endpoints**. Do not submit confidential data, PII, passwords, or company secrets into the text processor.
    

* * *

## 📜 Acknowledgements

-   Built securely with [Streamlit](https://streamlit.io/)
    
-   TTS generation wrapper by [edge-tts](https://github.com/rany2/edge-tts)
    
-   Audio manipulation handled by [pydub](https://github.com/jiaaro/pydub)