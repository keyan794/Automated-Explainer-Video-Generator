import os
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import ImageClip, concatenate_videoclips, AudioFileClip

INPUT_FILE = "input/announcement.txt"
SLIDE_DIR = "slides"
AUDIO_DIR = "audio"
OUTPUT_FILE = "output/final_video.mp4"

SLIDE_DURATION = 3
WIDTH, HEIGHT = 1280, 720

os.makedirs(SLIDE_DIR, exist_ok=True)
os.makedirs(AUDIO_DIR, exist_ok=True)


def read_text():
    if not os.path.exists(INPUT_FILE):
        raise Exception("Input file not found")

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if len(content) == 0:
        raise Exception("Input text is empty")

    return [line.strip() for line in content.split("\n") if line.strip()]


def create_slide(text, index):
    img = Image.new("RGB", (WIDTH, HEIGHT), color=(20, 30, 50))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 48)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (WIDTH - text_width) / 2
    y = (HEIGHT - text_height) / 2

    draw.text((x, y), text, fill="white", font=font)

    path = f"{SLIDE_DIR}/slide_{index}.png"
    img.save(path)

    return path


def create_audio(text, index):
    tts = gTTS(text=text, lang="en")

    path = f"{AUDIO_DIR}/audio_{index}.mp3"
    tts.save(path)

    return path


def build_video(slides, audios):

    clips = []

    for img, audio in zip(slides, audios):

        audio_clip = AudioFileClip(audio)

        clip = (
            ImageClip(img)
            .set_duration(audio_clip.duration)
            .set_audio(audio_clip)
        )

        clips.append(clip)

    final = concatenate_videoclips(clips)

    final.write_videofile(OUTPUT_FILE, fps=24)


def main():

    lines = read_text()

    slides = []
    audios = []

    for i, line in enumerate(lines):

        slide = create_slide(line, i)
        audio = create_audio(line, i)

        slides.append(slide)
        audios.append(audio)

    build_video(slides, audios)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERROR:", e)