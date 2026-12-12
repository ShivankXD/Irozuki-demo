import subprocess
from pathlib import Path
T = Path(__file__).parent
def place(title, x, y, w, h, top=True):
    cmd = ["powershell", "-NoProfile", "-File", str(T / "layout.ps1"), "-Title", title,
           "-X", str(x), "-Y", str(y), "-W", str(w), "-H", str(h)]
    if top: cmd.append("-Top")
    subprocess.run(cmd, check=True)
def minimize(title):
    subprocess.run(["powershell", "-NoProfile", "-File", str(T / "layout.ps1"), "-Title", title,
                    "-X", "0", "-Y", "0", "-W", "100", "-H", "100", "-Min"], check=True)
def close(title):
    subprocess.run(["powershell", "-NoProfile", "-File", str(T / "closewin.ps1"), "-Title", title], check=True)
