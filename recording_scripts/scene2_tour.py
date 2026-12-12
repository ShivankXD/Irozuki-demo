"""Scene 2: walk through every page of the Irozuke website like a visitor would."""
import sys
import time
import traceback
import arrange
from demo_lib import Human, launch

URL = "http://localhost:5500/5_9_connected.html"
RECORD = "--record" in sys.argv
if RECORD:
    from rec import Recorder


def step(name, fn):
    try:
        print("->", name, flush=True)
        fn()
    except Exception:
        print("!! step failed:", name)
        traceback.print_exc()


for t in ("Irozuke Backend", "Irozuke Frontend", "Irozuke GPU"):
    arrange.minimize(t)
pw, ctx, page = launch(0, 0, 1536, 816, URL, profile="edge_profile_tour")
page.wait_for_load_state("load")
time.sleep(1)
arrange.place("5_9_connected", 0, 0, 1920, 1020)
h = Human(page)
time.sleep(1.5)
h.move_xy(700, 400)

rec = Recorder("02_Website_Tour").start() if RECORD else None
time.sleep(2)


def nav(label):
    h.click(f'nav button:has-text("{label}")')
    time.sleep(1.2)


# ---------------------------------------------------------------- HOME
def home():
    time.sleep(5)  # hero before/after scan plays
    h.scroll_to_bottom_slowly(per=620, pause=(1.0, 1.8))
    time.sleep(1.5)
    h.scroll_top()
    time.sleep(1)
    h.hover('button:has-text("VIEW GALLERY")')
    time.sleep(0.8)


step("home", home)


# ---------------------------------------------------------------- STUDIO (look only; uploads are recorded separately)
def studio():
    nav("Studio")
    time.sleep(2)
    h.scroll_by(520)
    time.sleep(1.5)
    h.click("#tab-img")
    time.sleep(2.0)
    h.scroll_by(300)
    time.sleep(1.5)
    h.scroll_top()
    h.click("#tab-pdf")
    time.sleep(1.5)
    h.scroll_by(450)
    time.sleep(2)


step("studio", studio)


# ---------------------------------------------------------------- MODELS
def models():
    nav("Models")
    time.sleep(2.5)
    h.scroll_by(450)
    time.sleep(1.2)
    h.click("#mcard-1")
    time.sleep(2)
    h.click("#mcard-2")
    time.sleep(2)
    h.click("#mcard-0")
    time.sleep(2)
    h.scroll_by(520)
    time.sleep(1.2)
    # before/after slider
    handle = page.locator("#sliderHandle")
    handle.scroll_into_view_if_needed()
    time.sleep(0.8)
    b = handle.bounding_box()
    wrap = page.locator("#sliderWrap").bounding_box()
    h.move_xy(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
    page.mouse.down()
    for tx in (wrap["x"] + wrap["width"] * 0.8, wrap["x"] + wrap["width"] * 0.2, wrap["x"] + wrap["width"] * 0.55):
        h.move_xy(tx, b["y"] + b["height"] / 2, steps=45)
        time.sleep(0.5)
    page.mouse.up()
    time.sleep(1.5)
    h.scroll_by(520)
    time.sleep(1.2)
    for i in range(3):
        h.click(f'button[onclick="toggleExpand(\'exp-{i}\',\'earr-{i}\')"]')
        time.sleep(1.8)
        h.scroll_by(180)
    time.sleep(1)
    for i in (0, 1, 2):
        h.click(f"#dbtn-{i}")
        time.sleep(3.2)
    h.scroll_by(400)
    time.sleep(1.5)


step("models", models)


# ---------------------------------------------------------------- GALLERY
def gallery():
    nav("Gallery")
    time.sleep(2.5)
    h.scroll_by(380)
    time.sleep(1.5)
    opens = page.locator('#gallery-grid button[onclick^="openLightbox"]')
    reveals = page.locator('#gallery-grid button[onclick^="colorReveal"]')
    h.click(opens.nth(0))
    time.sleep(3)
    page.keyboard.press("Escape")
    page.evaluate("typeof closeLightbox==='function' && closeLightbox()")
    time.sleep(1)
    for i in range(3):
        h.click(reveals.nth(i))
        time.sleep(3)
        h.scroll_by(300)
        time.sleep(0.8)
    h.scroll_to_bottom_slowly(per=520, pause=(0.8, 1.4))
    time.sleep(1.5)


step("gallery", gallery)


# ---------------------------------------------------------------- PRICING
def pricing():
    nav("Pricing")
    time.sleep(2.5)
    h.scroll_to_bottom_slowly(per=560, pause=(1.2, 2.0))
    time.sleep(1.2)
    h.scroll_top()


step("pricing", pricing)


# ---------------------------------------------------------------- API
def api():
    nav("API")
    time.sleep(3)
    h.scroll_by(350)
    time.sleep(2)
    h.scroll_top()


step("api", api)


# ---------------------------------------------------------------- BETA ACCESS (client-side form, demo values)
def beta():
    nav("Beta Access")
    time.sleep(2)
    h.scroll_by(380)
    time.sleep(1)
    h.click('button:has-text("APPLY FOR BETA ACCESS")')   # empty submit -> validation message
    time.sleep(2)
    h.type("#betaName", "Demo Tester")
    h.type("#betaEmail", "demotester@gmail.com")
    h.click("#betaCountry")
    page.select_option("#betaCountry", "India")
    time.sleep(1)
    h.type("#betaReason", "I read a lot of black and white manga and want to see it in colour.", delay=(0.03, 0.08))
    time.sleep(1)
    h.scroll_by(250)
    h.click('.source-btn:has-text("Reddit")')
    time.sleep(1.2)
    h.click('button:has-text("APPLY FOR BETA ACCESS")')
    time.sleep(4)
    h.click('button:has-text("BACK TO HOME")')
    time.sleep(2)


step("beta", beta)


# ---------------------------------------------------------------- SIGN IN / SIGN UP
def auth():
    h.scroll_top()
    h.click("#signInBtn")
    time.sleep(1.5)
    h.type("#authEmail", "demo@irozuke.test")
    h.type("#authPassword", "demo-pass-123")
    h.click("#authRemember")
    time.sleep(0.8)
    h.click("#authSubmitBtn")
    time.sleep(3.5)
    page.keyboard.press("Escape")
    page.evaluate("closeAuthModal()")
    time.sleep(1.5)
    h.click("#signInBtn")
    time.sleep(1.2)
    h.click("#tab-signup")
    time.sleep(1.5)
    time.sleep(1.5)
    page.evaluate("closeAuthModal()")
    time.sleep(1.5)


step("auth", auth)

nav("Studio")
time.sleep(2)
if rec:
    rec.stop()
print("tour done")
ctx.close()
pw.stop()
