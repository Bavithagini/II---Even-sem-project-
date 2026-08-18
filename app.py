import streamlit as st
import asyncio
import edge_tts
import os
import time

# --- 1. ENHANCED PAGE CONFIG ---
st.set_page_config(
    page_title="EchoSync", 
    page_icon="🎙️", 
    layout="wide"
)

# Custom CSS for a "Glassmorphism" look
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: scale(1.02);
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. SIDEBAR FOR PROFESSIONAL CONTROLS ---
with st.sidebar:
    st.image("https://img.icons8.com/fluency/100/artificial-intelligence.png")
    st.title("⚙️ Lab Settings")
    st.subheader("Fine-Tuning")
    voice_speed = st.slider("Speech Rate (Speed)", 0.5, 2.0, 1.0, 0.1)
    pitch = st.slider("Vocal Pitch", -20, 20, 0, 1)
    st.info("Professional Mode: Adjusting the Hertz (Hz) and Prosody.")

# --- 3. MAIN INTERFACE ---
st.title("🎙️ EchoSync: ")
st.markdown("#### *Bridging the Linguistic Gap in Code-Switched Communication*")

# Create two columns: Left for input, Right for the "Magic" output
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### ✍️ Enter Text")
    user_text = st.text_area(
        "", 
        placeholder="Try: Hello nanba, epadi iruka? (I am EchoSync!)",
        height=150
    )
# --- 1. ADD THIS HELPER FUNCTION AT THE TOP (Below imports) ---
def trigger_instant_speech(text_to_speak):
    """Generates and plays audio immediately."""
    output_file = "quick_voice.mp3"
    with st.spinner("✨ Magic happening..."):
        asyncio.run(edge_tts.Communicate(text_to_speak, "en-IN-NeerjaNeural").save(output_file))
        time.sleep(0.5) # Short buffer for file writing
        with open(output_file, "rb") as f:
            audio_bytes = f.read()
        
        # Autoplay=True is the key for kids!
        st.audio(audio_bytes, format="audio/mp3", autoplay=True)
        st.balloons() # Visual celebration

# --- 2. UPDATE YOUR BUTTON SECTION ---
st.markdown("##### 🚀 Quick Phrases for Kids (Click to speak instantly!):")
quick_col1, quick_col2, quick_col3 = st.columns(3)

with quick_col1:
    if st.button("🐱 Meow!"):
        trigger_instant_speech("I am a little cat, meow meow!")

with quick_col2:
    if st.button("🦸 I am Batman"):
        trigger_instant_speech("I am vengeance, I am the night, I am EchoSync!")

with quick_col3:
    if st.button("🍦 Ice Cream"):
        trigger_instant_speech("Enaku ice cream saapda romba pidikum!")
 
    

with col2:
    st.markdown("### 🔊 Output")
    generate_btn = st.button("✨Generate Magic ✨")
    
    if generate_btn:
        if user_text:
            output_file = "echo_voice.mp3"
            
            # Formatting pitch and speed for edge-tts
            speed_str = f"{'+' if voice_speed >= 1 else ''}{int((voice_speed-1)*100)}%"
            pitch_str = f"{'+' if pitch >= 0 else ''}{pitch}Hz"
            
            with st.spinner("🔮 Casting a spell on the voice..."):
                try:
                    communicate = edge_tts.Communicate(
                        user_text, 
                        "en-IN-NeerjaNeural",
                        rate=speed_str,
                        pitch=pitch_str
                    )
                    asyncio.run(communicate.save(output_file))
                    
                    time.sleep(1)
                    if os.path.exists(output_file):
                        with open(output_file, "rb") as f:
                            st.audio(f.read(), format="audio/mp3")
                        st.balloons() # Visual celebration for kids!
                        st.success("Success! Click play above.")
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Write something first!")

# --- 4. DATA SCIENCE SECTION ---
st.divider()
expander = st.expander("🔬 View Technical Neural Logs (For Professionals)")
with expander:
    st.json({
        "Model": "Neural Parametric Waveform Synthesis",
        "Sampling Rate": "24,000 Hz",
        "Bitrate": "32kbps",
        "Language": "Multilingual Phonetic Map (en-IN)"
    })

st.divider()
st.caption("Developed by Bavithagini U | AI&DS @DGCT")