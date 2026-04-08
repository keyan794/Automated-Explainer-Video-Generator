from fastapi import FastAPI
import subprocess

app = FastAPI()

@app.post("/generate-video")
def generate_video():

    try:
        subprocess.run(["python", "generate_video.py"], check=True)
        return {"status": "success", "message": "Video generated"}

    except Exception as e:
        return {"status": "error", "message": str(e)}