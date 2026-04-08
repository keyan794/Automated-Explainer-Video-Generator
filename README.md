📖 Description

Automatically generates explainer videos from structured text input.

⚙️ Workflow Steps
Read text input file
Validate input
Convert text → speech (gTTS)
Generate slides (Pillow)
Combine slides + audio (MoviePy)
Export final video (.mp4)

🎥 Output
output/final_video.mp4

🧠 Key Features
Dynamic slide duration based on narration
One-to-one mapping of slides and audio
Fully automated video generation

⚠️ Known Limitations
Long text may overflow (no wrapping implemented)
Uses local file system (not cloud-ready)

🚀 Improvements
Add text wrapping for better slide formatting
Add templates/themes
Support multi-line slides
Deploy API as cloud service

🏗️ Architecture
n8n Workflow
      │
      ▼
File Input → Validation → Processing
      │
      ▼
FastAPI (for video generation)
      │
      ▼
Python Script
      ├─ gTTS (audio)
      ├─ Pillow (slides)
      └─ MoviePy + FFmpeg (video)
      │
      ▼
      
Final Output Files
▶️ How to Run
1. Install Dependencies
pip install fastapi uvicorn moviepy gTTS pillow imageio imageio-ffmpeg
2. Start API Server (for video)
uvicorn video_api:app --port 8000
3. Run n8n
n8n

Open:

http://localhost:5678
4. Execute Workflows
Import workflow JSON files
Click Execute Workflow
