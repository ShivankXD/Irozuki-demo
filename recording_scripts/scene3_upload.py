"""Scene 3: upload a manga file through the Studio page and let the real backend colour it.
usage: scene3_upload.py NAME FILE pdf|img GANs|STYLIZE|SEGMENT [--record] [--view]"""
import json
import sys
import time
import traceback
from pathlib import Path

import arrange
from demo_lib import Human, launch

name, file_path, kind, model = sys.argv[1:5]
RECORD = "--record" in sys.argv
URL = "http://localhost:5500/5_9_connected.html"
TERM_W = 650

# right-hand column: backend log on top, GPU monitor below; http.server stays out of the way
arrange.place("Irozuke Backend", 1270, 0, TERM_W, 690)
arrange.place("Irozuke GPU", 1270, 690, TERM_W, 330)
arrange.minimize("Irozuke Frontend")

pw, ctx, page = launch(0, 0, 1016, 816, URL, profile="edge_profile_upload")
page.wait_for_load_state("load")
time.sleep(1)
arrange.place("5_9_connected", 0, 0, 1270, 1020)
h = Human(page)
h.move_xy(500, 400)
time.sleep(1.0)

rec = None
if RECORD:
    from rec import Recorder
    rec = Recorder(name).start()
time.sleep(2)

result = {"name": name, "file": file_path, "kind": kind, "model": model}
t_start = time.time()
try:
    h.click('nav button:has-text("Studio")')
    time.sleep(2.0)
    h.scroll_by(420)
    time.sleep(1.0)
    if kind == "img":
        h.click("#tab-img")
        time.sleep(1.5)
        zone, sel_model, btn = "#imgZone", ".model-pick-img", 'button:has-text("COLORIZE PANEL")'
    else:
        zone, sel_model, btn = "#pdfZone", ".model-pick", 'button:has-text("COLORIZE CHAPTER")'
    h.hover(zone)
    with page.expect_file_chooser() as fc:
        h.click(zone)
    fc.value.set_files(file_path)
    time.sleep(2.2)
    h.scroll_by(300)
    time.sleep(1.2)
    h.click(f'{sel_model}:has-text("{model}")')
    time.sleep(1.5)
    h.click(btn)
    t0 = time.time()
    # wait for the result card or an error box
    res_sel = f"#irozuke-result-{kind}:not(.hidden)"
    err_sel = f"#{kind}Error:not(.hidden)"
    page.wait_for_selector(f"{res_sel}, {err_sel}", timeout=25 * 60 * 1000)
    result["seconds"] = round(time.time() - t0, 1)
    if page.locator(err_sel).count() and page.locator(err_sel).is_visible():
        result["error"] = page.locator(f"#{kind}ErrorMsg").inner_text()
        print("ERROR shown:", result["error"])
        time.sleep(5)
    else:
        time.sleep(2.5)
        meta = page.locator(f"#irozuke-result-{kind}-meta").inner_text()
        result["meta"] = meta
        result["job_id"] = meta.split("·")[0].replace("Job", "").strip()
        print("DONE:", meta, flush=True)
        time.sleep(4)
        if kind == "pdf" and "--view" in sys.argv:
            h.click(f"#irozuke-result-{kind}-dl")
            time.sleep(6)
            h.scroll_by(900, duration=2.2)
            time.sleep(2)
            h.scroll_by(900, duration=2.2)
            time.sleep(2)
            h.scroll_by(900, duration=2.2)
            time.sleep(3)
        else:
            h.scroll_by(300)
            time.sleep(3)
except Exception:
    traceback.print_exc()
    result["exception"] = True
finally:
    if rec:
        rec.stop()
    Path(__file__).with_name(f"result_{name}.json").write_text(json.dumps(result, indent=2))
    ctx.close()
    pw.stop()
print(json.dumps(result))
