import edge_tts
import asyncio
import os
import re
import tempfile
from pydub import AudioSegment
import time

VOICES = {
    "Female (Sreymom)": "km-KH-SreymomNeural",
    "Male (Piseth)": "km-KH-PisethNeural"
}

# Edge-TTS works best with chunks under ~1500 chars to prevent network drops
MAX_CHUNK_SIZE = 1200  

async def _fetch_audio_chunk(text, voice, output_path, retries=3):
    """Generates audio for a single text chunk with error handling and retries."""
    for attempt in range(retries):
        try:
            communicate = edge_tts.Communicate(text, voice)
            await communicate.save(output_path)
            return True
        except Exception as e:
            if attempt == retries - 1:
                raise Exception(f"Failed after {retries} attempts. Error: {str(e)}")
            time.sleep(2) # Wait before retry

def split_text_smartly(text):
    """Splits text by Khmer full stop (។), standard punctuation, or newlines without exceeding MAX_CHUNK_SIZE."""
    raw_sentences = text.replace('\n', '។').split('។')
    chunks = []
    current_chunk = ""
    
    for sentence in raw_sentences:
        sentence = sentence.strip()
        if not sentence: continue
        
        # If adding sentence exceeds limit, push current_chunk and start new
        if len(current_chunk) + len(sentence) > MAX_CHUNK_SIZE:
            if current_chunk:
                chunks.append(current_chunk + '។')
            current_chunk = sentence
        else:
            current_chunk += (" " if current_chunk else "") + sentence
            
    if current_chunk:
        chunks.append(current_chunk + '។')
        
    return chunks

def process_and_merge_khmer(text, voice_key, bitrate="192k", progress_callback=None):
    """
    Parses text for tags like [laugh], [pause:2s], generates TTS, and merges.
    """
    voice = VOICES[voice_key]
    
    # Extract tags e.g. "សួស្តី [laugh]" -> ["សួស្តី ", "[laugh]", ""]
    parts = re.split(r'(\[[a-zA-Z0-9_:]+\])', text)
    
    combined_audio = AudioSegment.empty()
    total_parts = len([p for p in parts if p.strip()])
    processed_count = 0
    
    with tempfile.TemporaryDirectory() as temp_dir:
        for i, part in enumerate(parts):
            part = part.strip()
            if not part: continue
            
            # Handle Built-in / Custom Tags
            if part.startswith('[') and part.endswith(']'):
                tag = part[1:-1].lower()
                
                if tag.startswith("pause:"):
                    # Example [pause:1.5s]
                    try:
                        seconds = float(tag.split(':')[1].replace('s', ''))
                        combined_audio += AudioSegment.silent(duration=int(seconds * 1000))
                    except:
                        pass # Ignore malformed pause tags
                else:
                    # Look for audio asset (laugh, cry, sigh)
                    asset_path = os.path.join("assets", f"{tag}.mp3")
                    if os.path.exists(asset_path):
                        effect = AudioSegment.from_mp3(asset_path)
                        # Normalize frame rate to prevent pitch issues when merging
                        effect = effect.set_frame_rate(24000).set_channels(1)
                        combined_audio += effect
            else:
                # Handle actual text generation
                text_chunks = split_text_smartly(part)
                for chunk_idx, chunk in enumerate(text_chunks):
                    temp_file = os.path.join(temp_dir, f"chunk_{i}_{chunk_idx}.mp3")
                    asyncio.run(_fetch_audio_chunk(chunk, voice, temp_file))
                    
                    speech_segment = AudioSegment.from_mp3(temp_file)
                    speech_segment = speech_segment.set_frame_rate(24000).set_channels(1)
                    combined_audio += speech_segment
                    
            processed_count += 1
            if progress_callback:
                progress_callback(processed_count / total_parts, f"Processing element {processed_count}/{total_parts}...")

        # Export final merged compilation with requested bitrate
        os.makedirs("output", exist_ok=True)
        final_output_path = os.path.join("output", "final_khmer_speech.mp3")
        combined_audio.export(final_output_path, format="mp3", bitrate=bitrate)
        
    return final_output_path