import streamlit as st
from gtts import gTTS
from langdetect import detect
import io

st.title("🌍 Multilingual Audio Generator")
st.write("Upload text documents, and this tool will automatically detect the language and generate a spoken audio file for each one.")

# 1. Enable multiple file uploads!
uploaded_files = st.file_uploader("Upload .txt files", type=["txt"], accept_multiple_files=True)

# 2. Check if the list of files is not empty
if uploaded_files:
    st.write(f"### Processing {len(uploaded_files)} file(s)...")
    st.markdown("---")
    
    # 3. Loop through every file they uploaded
    for uploaded_file in uploaded_files:
        st.markdown(f"**📄 File:** `{uploaded_file.name}`")
        
        # Read the text from the current file
        text_content = uploaded_file.getvalue().decode("utf-8")
        
        if not text_content.strip():
            st.error("⚠️ This file is empty. Skipping...")
            st.markdown("---")
            continue # Skip to the next file
            
        with st.spinner(f"Generating audio for {uploaded_file.name}..."):
            try:
                # Detect the language
                detected_lang = detect(text_content)
                st.success(f"✅ Language detected: **{detected_lang}**")
                
                # Convert text to audio
                tts = gTTS(text=text_content, lang=detected_lang, slow=False)
                
                # Save the audio to memory
                audio_buffer = io.BytesIO()
                tts.write_to_fp(audio_buffer)
                audio_buffer.seek(0)
                
                # Display an audio player
                st.audio(audio_buffer, format="audio/mp3")
                
                # Provide a download button with a UNIQUE KEY
                original_name = uploaded_file.name.replace('.txt', '')
                st.download_button(
                    label=f"⬇️ Download {original_name}_{detected_lang}.mp3",
                    data=audio_buffer,
                    file_name=f"{original_name}_{detected_lang}.mp3",
                    mime="audio/mpeg",
                    key=f"download_{uploaded_file.name}" # This is required for loops!
                )
                
            except Exception as e:
                st.error(f"❌ An error occurred with this file: {e}")
                
        # Draw a line between each file's results
        st.markdown("---")