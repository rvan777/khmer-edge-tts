import streamlit as st
import os
from tts_engine import process_and_merge_khmer, VOICES

st.set_page_config(page_title="Advanced Khmer TTS Engine", page_icon="🇰🇭", layout="wide")

st.title("🇰🇭 Advanced Khmer TTS (Batch Processor)")
st.markdown("""
This tool processes large files safely, allowing you to maximize limits while avoiding Edge-TTS timeouts.
**Pro-tip:** You can insert tags in your text to make it sound human! 
* `[pause:1s]` : Adds a 1 second silence.
* `[laugh]`, `[cry]`, `[sigh]` : Adds human sounds (Ensure you put `laugh.mp3` in the `/assets` folder).
""")

# Layout Setup
col1, col2 = st.columns([2, 1])

with col1:
    input_method = st.radio("Input Method:", ("Paste Text", "Upload .txt File"))
    final_text = ""
    
    if input_method == "Paste Text":
        final_text = st.text_area("Khmer Text:", height=250, placeholder="សួស្តី! [pause:1s] តើអ្នកសុខសប្បាយទេ? [laugh]")
    else:
        uploaded_file = st.file_uploader("Upload your text file", type=['txt'])
        if uploaded_file is not None:
            final_text = uploaded_file.read().decode("utf-8")
            st.info(f"Loaded {len(final_text.split())} words from file.")

with col2:
    st.markdown("### Settings")
    selected_voice = st.selectbox("Voice Model:", options=list(VOICES.keys()))
    
    # Audio bit rates standard for MP3
    bit_rates = {"Standard (128 kbps)": "128k", "High Quality (192 kbps)": "192k", "Studio (320 kbps)": "320k"}
    selected_bitrate_key = st.selectbox("Output Engine Bitrate:", options=list(bit_rates.keys()), index=1)
    selected_bitrate = bit_rates[selected_bitrate_key]

if st.button("🚀 Generate Natural Speech", type="primary", use_container_width=True):
    if not final_text.strip():
        st.error("Please provide text to process.")
    else:
        progress_bar = st.progress(0.0)
        status_text = st.empty()
        
        def update_ui(progress_ratio, message):
            progress_bar.progress(progress_ratio)
            status_text.text(message)

        with st.spinner("Initializing batch processor..."):
            try:
                final_audio_file = process_and_merge_khmer(
                    text=final_text, 
                    voice_key=selected_voice,
                    bitrate=selected_bitrate,
                    progress_callback=update_ui
                )
                
                status_text.text("✅ Synthesis Complete!")
                st.success("Your audio is ready!")
                
                # Expose audio player and download
                with open(final_audio_file, "rb") as audio_file:
                    audio_bytes = audio_file.read()
                    st.audio(audio_bytes, format='audio/mp3')
                    
                    st.download_button(
                        label="⬇️ Download High-Res Audio",
                        data=audio_bytes,
                        file_name="khmer_output_pro.mp3",
                        mime="audio/mp3",
                        use_container_width=True
                    )
            except Exception as e:
                st.error(f"❌ An error occurred during processing: {str(e)}")