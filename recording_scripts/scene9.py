import subprocess, time
from pathlib import Path
from rec import Recorder
import arrange
T = Path(__file__).parent
flag = T / "go.flag"; flag.unlink(missing_ok=True)
subprocess.Popen(["wt.exe", "-w", "new", "new-tab", "--title", "Irozuke Files", "--suppressApplicationTitle",
                  "powershell.exe", "-NoLogo", "-NoExit", "-ExecutionPolicy", "Bypass", "-File", str(T / "term_files.ps1")])
arrange.place("Irozuke Files", 0, 0, 1920, 1020)
time.sleep(1.5)
rec = Recorder("11_Output_Files_Terminal").start()
flag.write_text("go")
time.sleep(38)
rec.stop()
flag.unlink(missing_ok=True)
arrange.close("Irozuke Files")
