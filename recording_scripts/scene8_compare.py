"""Scene 8: original (left) and colourised output (right), same pages, side by side in Edge's PDF viewer.
usage: scene8_compare.py NAME ORIGINAL.pdf COLORIZED.pdf START_PAGE"""
import subprocess
import sys
import time
from pathlib import Path

import arrange
from demo_lib import Human, launch
from rec import Recorder

name, orig, colored, start = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
T = Path(__file__).parent


def url(p):
    return "file:///" + p.replace("\\", "/").replace(" ", "%20").replace("[", "%5B").replace("]", "%5D") + f"#page={start}&view=FitH"


pw1, ctx1, p1 = launch(0, 0, 768, 816, url(orig), profile="edge_profile_cmp_a")
time.sleep(2.5)
pw2, ctx2, p2 = launch(768, 0, 768, 816, url(colored), profile="edge_profile_cmp_b", pw=pw1)
time.sleep(2.5)
arrange.place(Path(colored).name, 960, 0, 960, 1020)

h1, h2 = Human(p1), Human(p2)
h1.move_xy(480, 600)
h2.move_xy(480, 600)
time.sleep(1.0)
rec = Recorder(name).start()
time.sleep(3)
for i in range(5):
    for h in (h1, h2):
        h.scroll_by(780, duration=1.3)
    time.sleep(3.2)
time.sleep(2)
rec.stop()
ctx1.close(); pw1.stop()
ctx2.close()
