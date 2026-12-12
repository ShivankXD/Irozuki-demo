import subprocess, sys, time, socket
from pathlib import Path
from rec import Recorder
import arrange
T = Path(__file__).parent

def wt(title, script):
    subprocess.Popen(["wt.exe", "-w", "new", "new-tab", "--title", title, "--suppressApplicationTitle",
                      "powershell.exe", "-NoLogo", "-NoExit", "-ExecutionPolicy", "Bypass", "-File", str(T / script)])

# all three windows exist (and tile the whole frame) before the recording starts
wt("Irozuke Backend", "term_backend.ps1")
arrange.place("Irozuke Backend", 0, 0, 1100, 1020)
wt("Irozuke Frontend", "term_frontend.ps1")
arrange.place("Irozuke Frontend", 1100, 0, 820, 400)
wt("Irozuke GPU", "term_gpu.ps1")
arrange.place("Irozuke GPU", 1100, 400, 820, 620)
print("windows placed", flush=True)

def wait_port(port, timeout=150):
    t0 = time.time()
    while time.time() - t0 < timeout:
        with socket.socket() as s:
            s.settimeout(0.5)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return True
        time.sleep(0.5)
    return False

flag = T / "go.flag"
flag.unlink(missing_ok=True)
time.sleep(2)
rec = Recorder("01_Setup_and_Servers_Terminal").start()
flag.write_text("go")
print("backend up:", wait_port(8000), flush=True)
print("frontend up:", wait_port(5500), flush=True)
time.sleep(24)
rec.stop()
flag.unlink(missing_ok=True)
