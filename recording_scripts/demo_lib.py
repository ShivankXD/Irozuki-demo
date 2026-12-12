"""Helpers that drive a real (headed) Edge window the way a person would:
smooth mouse travel, slow typing, gentle scrolling. A small pointer dot is injected
into the page because synthetic mouse events do not move the OS cursor."""
import random
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

CURSOR_JS = """
(() => {
  if (window.__cur) return;
  const mk = () => {
    if (!document.body) return setTimeout(mk, 30);
    const d = document.createElement('div');
    d.id = '__cur';
    d.style.cssText = 'position:fixed;left:0;top:0;width:22px;height:22px;z-index:2147483647;pointer-events:none;' +
      'transform:translate(-100px,-100px);transition:none;';
    d.innerHTML = '<svg width="22" height="22" viewBox="0 0 22 22"><path d="M2 1 L2 17 L6.5 13 L9.5 20 L12.5 18.7 L9.6 12 L15.5 12 Z" fill="#fff" stroke="#000" stroke-width="1.6" stroke-linejoin="round"/></svg>';
    document.body.appendChild(d);
    window.__cur = d;
    document.addEventListener('mousemove', e => { d.style.transform = 'translate(' + e.clientX + 'px,' + e.clientY + 'px)'; }, true);
  };
  mk();
})();
"""


class Human:
    def __init__(self, page):
        self.page = page
        self.x, self.y = 400, 300

    # ---- pacing -------------------------------------------------------
    def pause(self, a=0.6, b=1.4):
        time.sleep(random.uniform(a, b))

    # ---- mouse --------------------------------------------------------
    def move_xy(self, tx, ty, steps=None):
        dist = ((tx - self.x) ** 2 + (ty - self.y) ** 2) ** 0.5
        steps = steps or max(12, min(70, int(dist / 12)))
        sx, sy = self.x, self.y
        for i in range(1, steps + 1):
            t = i / steps
            e = t * t * (3 - 2 * t)  # smoothstep
            self.page.mouse.move(sx + (tx - sx) * e, sy + (ty - sy) * e)
            time.sleep(0.008)
        self.x, self.y = tx, ty

    def locate(self, target):
        return self.page.locator(target).first if isinstance(target, str) else target

    def hover(self, target, dwell=0.4):
        loc = self.locate(target)
        loc.evaluate("e => e.scrollIntoView({block:'center', behavior:'instant'})")
        time.sleep(0.35)
        box = loc.bounding_box()
        self.move_xy(box["x"] + box["width"] / 2 + random.uniform(-6, 6),
                     box["y"] + box["height"] / 2 + random.uniform(-3, 3))
        time.sleep(dwell)
        return loc

    def click(self, target, dwell=0.35):
        loc = self.hover(target, dwell)
        self.page.mouse.down()
        time.sleep(0.07)
        self.page.mouse.up()
        return loc

    def type(self, target, text, delay=(0.05, 0.13)):
        self.click(target)
        for ch in text:
            self.page.keyboard.type(ch)
            time.sleep(random.uniform(*delay))

    # ---- scrolling ----------------------------------------------------
    def scroll_by(self, dy, duration=1.6):
        steps = max(8, int(duration * 30))
        done = 0
        for i in range(1, steps + 1):
            t = i / steps
            e = t * t * (3 - 2 * t)
            target = dy * e
            self.page.mouse.wheel(0, target - done)
            done = target
            time.sleep(duration / steps)

    def scroll_to_bottom_slowly(self, per=700, pause=(0.8, 1.6)):
        while True:
            before = self.page.evaluate("window.scrollY")
            self.scroll_by(per)
            time.sleep(random.uniform(*pause))
            after = self.page.evaluate("window.scrollY")
            if after - before < 5:
                break

    def scroll_top(self):
        self.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})")
        time.sleep(1.2)


def launch(x=0, y=0, w=1280, h=1020, url=None, profile="edge_profile", scale=1.0, pw=None):
    """Open a fresh-profile Edge window at the given screen position (in CSS/DIP px)."""
    pw = pw or sync_playwright().start()
    prof = Path(__file__).parent / profile
    ctx = pw.chromium.launch_persistent_context(
        str(prof),
        channel="msedge",
        headless=False,
        no_viewport=True,
        accept_downloads=True,
        chromium_sandbox=True,
        ignore_default_args=["--enable-automation"],
        args=[
            f"--window-position={x},{y}",
            f"--window-size={w},{h}",
            "--disable-infobars",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-features=msEdgeSidebar,EdgeCollections,msShowFeatureRecommendation,msEdgeShoppingUI",
            "--hide-crash-restore-bubble",
            "--disable-session-crashed-bubble",
        ],
    )
    ctx.add_init_script(CURSOR_JS)
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    if url:
        page.goto(url)
    return pw, ctx, page
