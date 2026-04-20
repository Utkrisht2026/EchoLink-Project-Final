#  EchoLink – Emotion-Aware Speech Translation

##  Overview
EchoLink is a speech-to-speech AI system that translates language while preserving **emotion, intensity, and gestures**.

##  Pipeline
Speech → Text → Emotion → Intensity → Translation → TTS → Gesture

##  Models
- Whisper → Speech-to-Text  
- DistilRoBERTa → Emotion Detection  
- NLLB-200 → Translation  
- gTTS → Text-to-Speech (modulated)

##  Features
- Multilingual translation  
- Emotion + confidence + secondary emotion  
- Intensity (High/Low)  
- Human-like voice modulation  
- GIF-based gesture system  
- CLI + Tkinter + Streamlit UI  

##  TTS
Speed + Pitch + Volume + Pauses + Random variation → Natural voice

##  Gestures
Emotion + Intensity → `emotion_intensity.gif`

##  Fixes
GIF display ✔ | Streamlit animation ✔ | CLI path ✔ | TTS improved ✔

##  Decisions
No heavy TTS (kept lightweight & explainable)
