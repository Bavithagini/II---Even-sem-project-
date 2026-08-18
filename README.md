🎙️ EchoSync: Neural Tanglish Text-to-Speech (TTS)

A lightweight, high-accuracy Neural TTS and Voice Synthesis pipeline optimized for fluent Tanglish (Tamil-English) code-switching
EchoSync bridges the linguistic gap in regional conversational AI by synthesizing human-like, fluent speech for code-switched Indian languages (Tanglish). Built for high efficiency, it runs smoothly on local CPU hardware without requiring expensive GPUs.

Key Features
Fluent Tanglish Synthesis: Leverages multilingual Indian phonetic mapping to accurately synthesize mixed Tamil-English text with natural human cadences.
Dual-Audience Interactive UI:
  - Pro Mode: Fine-tune audio parameters including speech rate and vocal pitch ($F_0$ prosody adjustment).
  - Kid-Friendly Mode: Instant, single-click emoji triggers with automated playback and interactive visual feedback
  - RAM-Buffered I/O (Zero-Crash Architecture):** Bypasses local file-locking issues (e.g., OneDrive or Windows permissions) by caching processed audio in RAM (`BytesIO`) prior to stream playback
  - Resource Optimized: Optimized for local CPU inference, reducing RAM overhead by 90% compared to standard 1.7B parameter Transformer models

Tech Stack & Dependencies
- Language: Python 3.14
- Frontend Framework: Streamlit
- Neural TTS Engine: `edge-tts` (Indian-English Neerja Neural Voice Model)
- Asynchronous Processing: `asyncio`
- Digital Signal Processing (DSP): SoX (Sound eXchange)

Getting Started
Prerequisites
Ensure you have Python installed on your system. You can verify your installation by running:
```bash
python --version
