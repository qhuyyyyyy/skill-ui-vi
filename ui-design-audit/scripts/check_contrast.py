#!/usr/bin/env python3
"""WCAG contrast check for the design tokens.

usage: check_contrast.py [tokens.css] [--lang vi|en]
Reads the dark theme (:root) and the light theme ([data-theme="light"]) and reports contrast ratios.
Rules: text-1 >= 7, text-2 >= 4.5, semantic colors (positive/negative/caution) >= 4.5 on surface-1/2,
text-3 >= 3 (metadata only; 3-4.5 is reported as NOTE). Exit 1 on any FAIL.
"""
import re, sys, os
from pathlib import Path

L = {"en": {"note": "metadata only", "ok": "ok", "fail": "FAIL", "n": "NOTE"},
     "vi": {"note": "chỉ cho metadata", "ok": "đạt", "fail": "HỎNG", "n": "LƯU Ý"}}

def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

def lum(h):
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)

def block(css, selector):
    m = re.search(re.escape(selector) + r"\s*\{(.*?)\n\}", css, re.S)
    return dict(re.findall(r"--([\w-]+)\s*:\s*(#[0-9a-fA-F]{6})\b", m.group(1))) if m else {}

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lang = os.environ.get("UI_AUDIT_LANG", "en")
    if "--lang" in sys.argv:
        lang = sys.argv[sys.argv.index("--lang") + 1]
        args = [a for a in args if a != lang]
    T = L.get(lang, L["en"])
    css = Path(args[0] if args else "tokens.css").read_text(encoding="utf-8")
    dark = block(css, ":root")
    light = {**dark, **block(css, '[data-theme="light"]')}
    fails = 0
    for name, v in (("dark", dark), ("light", light)):
        print(f"[{name}]")
        for fg in ("text-1", "text-2", "text-3", "positive", "negative", "caution"):
            if fg not in v:
                continue
            bgs = ("bg", "surface-1", "surface-2", "surface-3") if fg.startswith("text") else ("surface-1", "surface-2")
            for bg in bgs:
                r = ratio(v[fg], v[bg])
                need = {"text-1": 7, "text-2": 4.5, "text-3": 3}.get(fg, 4.5)
                if r < need:
                    status, fails = T["fail"], fails + 1
                elif fg == "text-3" and r < 4.5:
                    status = f"{T['n']} ({T['note']})"
                else:
                    status = T["ok"]
                print(f"  {fg:<9} on {bg:<10} {r:5.2f}:1  need {need}  {status}")
    print("\n" + ("all required pairs pass" if not fails else f"{fails} failing pair(s)"))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
