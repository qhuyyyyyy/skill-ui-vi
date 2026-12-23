#!/usr/bin/env python3
"""Capture screenshots of a web UI at several viewports and themes for the review loop.

usage: screenshot.py TARGET [--out DIR] [--sizes 1440x900,1024x768,375x812] [--themes dark,light] [--wait MS] [--full]
TARGET is an .html file path or an http(s) URL. Prints one line per saved PNG, flagging
HORIZONTAL-OVERFLOW (page wider than the viewport) and JS-ERRORS.
Needs: pip install playwright && playwright install chromium
"""
import sys, argparse
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--out", default="shots")
    ap.add_argument("--sizes", default="1440x900,1024x768,375x812")
    ap.add_argument("--themes", default="dark,light")
    ap.add_argument("--wait", type=int, default=800, help="ms to wait after load")
    ap.add_argument("--full", action="store_true", help="full-page screenshots")
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright is not installed: pip install playwright && playwright install chromium", file=sys.stderr)
        sys.exit(2)
    url = a.target if a.target.startswith(("http://", "https://", "file://")) else Path(a.target).resolve().as_uri()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for theme in a.themes.split(","):
            for size in a.sizes.split(","):
                w, h = (int(x) for x in size.lower().split("x"))
                ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme=theme)
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.goto(url)
                page.evaluate("t => { const d = document.documentElement; if (d.hasAttribute('data-theme')) d.dataset.theme = t; }", theme)
                page.wait_for_timeout(a.wait)
                overflow = page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                path = out / f"{theme}-{w}x{h}.png"
                page.screenshot(path=str(path), full_page=a.full)
                flags = (" HORIZONTAL-OVERFLOW" if overflow else "") + (f" JS-ERRORS={len(errors)}" if errors else "")
                print(f"{path}{flags}")
                ctx.close()
        browser.close()

if __name__ == "__main__":
    main()
