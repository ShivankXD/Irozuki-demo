"""Screen recorder: ffmpeg gdigrab on the whole desktop, taskbar cropped off."""
import subprocess
import time
from pathlib import Path

FFMPEG = "ffmpeg"
CROP_W, CROP_H = 1920, 1020          # physical px; keeps the taskbar out of frame
OUT_DIR = Path(r"E:\Downloads\Irozuke demo\videos")


class Recorder:
    def __init__(self, name):
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        self.path = OUT_DIR / f"{name}.mp4"
        self.p = None

    def start(self):
        cmd = [
            FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
            "-f", "gdigrab", "-framerate", "30", "-draw_mouse", "0", "-i", "desktop",
            "-vf", f"crop={CROP_W}:{CROP_H}:0:0",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(self.path),
        ]
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        time.sleep(1.2)
        return self

    def stop(self):
        if not self.p:
            return
        try:
            self.p.stdin.write(b"q")
            self.p.stdin.flush()
        except Exception:
            pass
        try:
            self.p.wait(timeout=40)
        except subprocess.TimeoutExpired:
            self.p.kill()
        self.p = None
        print("saved", self.path)
