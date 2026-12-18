"""Create original 9:16 Reels with Pillow, FFmpeg and Edge TTS."""
from __future__ import annotations
import asyncio
import json
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
W, H = 1080, 1920

def font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def wrap(draw, text: str, fnt, max_width: int):
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= max_width:
            current = trial
        else:
            if current: lines.append(current)
            current = word
    if current: lines.append(current)
    return lines

def make_frame(post: dict, text: str, index: int, total: int, path: Path):
    image = Image.new("RGB", (W, H), (13, 18, 34))
    d = ImageDraw.Draw(image)
    accent = (91, 190, 255) if post["account"] == "watch.ai.work" else (255, 190, 112)
    d.ellipse((690-index*12, 150, 1240-index*12, 700), outline=accent, width=9)
    d.ellipse((760-index*8, 220, 1170-index*8, 630), outline=(65, 82, 112), width=5)
    d.rounded_rectangle((72, 120, 1008, 1800), radius=42, fill=(23, 31, 53), outline=(55, 69, 98), width=3)
    d.text((125, 190), post["account"].upper(), font=font(30, True), fill=accent)
    d.rounded_rectangle((125, 280, 260, 294), radius=7, fill=accent)
    fnt = font(66, True)
    lines = wrap(d, text, fnt, 800)
    y = 560 if len(lines) <= 4 else 470
    for line in lines[:7]:
        d.text((125, y), line, font=fnt, fill=(250, 250, 248))
        y += 94
    d.text((125, 1640), f"{index+1:02d} / {total:02d}", font=font(30), fill=(175, 190, 214))
    image.save(path, quality=94)

async def make_voice(text: str, voice: str, path: Path):
    await edge_tts.Communicate(text, voice=voice, rate="-8%", volume="+0%").save(str(path))

def build_reel(post: dict, voice: str) -> Path:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg is required to render Reels.")
    OUT.mkdir(exist_ok=True)
    slug = post["account"].replace(".", "_") + "_" + post["date"]
    work = OUT / slug
    work.mkdir(parents=True, exist_ok=True)
    sentences = [post["hook"], *post["points"], post["takeaway"]]
    frames = []
    for i, sentence in enumerate(sentences):
        frame = work / f"frame_{i:02d}.png"
        make_frame(post, sentence, i, len(sentences), frame)
        frames.append(frame)
    audio = work / "voice.mp3"
    asyncio.run(make_voice(post["narration"], voice, audio))
    concat = work / "frames.txt"
    concat.write_text("".join(f"file '{p.name}'\nduration 5\n" for p in frames) + f"file '{frames[-1].name}'\n", encoding="utf-8")
    video = OUT / f"{slug}.mp4"
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-i",str(audio),"-vf","fps=30,zoompan=z='min(zoom+0.00045,1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p","-c:v","libx264","-preset","ultrafast","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",str(video)], check=True, capture_output=True)
    (OUT / f"{slug}.json").write_text(json.dumps(post, ensure_ascii=False, indent=2), encoding="utf-8")
    return video
