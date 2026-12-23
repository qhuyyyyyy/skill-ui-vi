#!/usr/bin/env python3
"""UI audit v2: scan front-end files for cheap / neon / "AI slop" patterns and design-system drift.

usage: audit_ui.py PATH [PATH ...] [--json] [--lang vi|en] [--fail-on warn]
exit code 1 when there are errors (or warnings with --fail-on warn).
Language: --lang or env UI_AUDIT_LANG (default: en).
"""
import re, sys, json, os, colorsys
from pathlib import Path

EXTS = {".html", ".css", ".scss", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".md"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "__pycache__"}

MSG = {
 "en": {
  "emoji": "emoji found; use an SVG icon or remove it",
  "gradient-text": "gradient text; use a solid text color",
  "text-shadow": "text-shadow creates glow; remove it",
  "neon": "color too vivid {raw} (saturation {s:.0%}); desaturate or use a token",
  "purple": "purple tone {raw}; the default AI palette, use neutrals",
  "glow": "colored or very blurry shadow looks like glow; use border/brightness",
  "heavy-weight": "font-weight 700+; use 400/500 (600 rarely)",
  "tailwind-neon": "Tailwind purple/pink/indigo class; use neutral tokens",
  "decorative-motion": "decorative animation; remove or use a 140ms transition",
  "hype-copy": "exclamation marks in UI copy; write calmly and specifically",
  "shouty-label": "UPPERCASE + letter-spacing; use sentence case (mono for labels)",
  "glass-overload": "{n} backdrop-blur uses; max 2 per screen",
  "type-scale": "{n} different font sizes {sizes}; stay on the scale",
  "pure-bw": "pure black/white; use graphite and off-white tokens",
  "no-focus-style": "outline removed without a replacement focus style",
  "no-focus-visible": "interactive elements but no :focus-visible style anywhere",
  "img-alt": "<img> without alt text",
  "lorem": "placeholder lorem ipsum; use realistic copy",
  "transition-all": "transition: all animates everything; list properties",
  "important": "{n} uses of !important; fix specificity instead",
  "reduced-motion": "motion without a prefers-reduced-motion fallback",
  "hardcoded-color": "hardcoded color; use var(--token)",
  "off-scale-spacing": "spacing {v}px is off the scale",
  "off-scale-radius": "border-radius {v}px is off the scale (6/10/14/20)",
 },
 "vi": {
  "emoji": "có emoji; thay bằng icon SVG hoặc xóa",
  "gradient-text": "chữ gradient; dùng màu chữ đặc",
  "text-shadow": "text-shadow tạo glow; xóa",
  "neon": "màu quá chói {raw} (bão hòa {s:.0%}); giảm bão hòa hoặc dùng token",
  "purple": "màu tím {raw}; bảng màu mặc định của AI, dùng màu trung tính",
  "glow": "bóng có màu hoặc blur lớn nhìn như glow; dùng viền/độ sáng",
  "heavy-weight": "font-weight 700+; dùng 400/500 (hiếm khi 600)",
  "tailwind-neon": "class Tailwind tím/hồng/indigo; dùng token trung tính",
  "decorative-motion": "animation trang trí; xóa hoặc dùng transition 140ms",
  "hype-copy": "dấu chấm than trong nội dung UI; viết điềm đạm, cụ thể",
  "shouty-label": "IN HOA + giãn chữ; dùng chữ thường câu (mono cho nhãn)",
  "glass-overload": "{n} chỗ backdrop-blur; tối đa 2 mỗi màn hình",
  "type-scale": "{n} cỡ chữ khác nhau {sizes}; dùng theo thang",
  "pure-bw": "đen/trắng tuyệt đối; dùng token graphite và trắng ngà",
  "no-focus-style": "bỏ outline mà không có kiểu focus thay thế",
  "no-focus-visible": "có phần tử tương tác nhưng không có style :focus-visible",
  "img-alt": "<img> thiếu alt",
  "lorem": "còn lorem ipsum; dùng nội dung thực tế",
  "transition-all": "transition: all animate mọi thứ; liệt kê thuộc tính",
  "important": "{n} chỗ dùng !important; sửa độ ưu tiên selector thay vì ép",
  "reduced-motion": "có chuyển động nhưng thiếu prefers-reduced-motion",
  "hardcoded-color": "màu viết cứng; dùng var(--token)",
  "off-scale-spacing": "spacing {v}px lệch thang",
  "off-scale-radius": "border-radius {v}px lệch thang (6/10/14/20)",
 },
}

EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u26FF\u2700-\u27BF\u2B50\u2B55\U0001F000-\U0001F2FF\uFE0F]")
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})\b")
RGB = re.compile(r"rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})")
HSL = re.compile(r"hsla?\(\s*(\d{1,3})(?:deg)?\s*[, ]\s*(\d{1,3})%\s*[, ]\s*(\d{1,3})%")
TW_NEON = re.compile(r"\b(?:bg|text|border|from|to|via|ring|shadow)-(?:purple|violet|fuchsia|pink|indigo)-(?:[3-6]00)\b")
TW_BOLD = re.compile(r"\bfont-(?:bold|extrabold|black)\b")
TW_ANIM = re.compile(r"\banimate-(?:pulse|bounce|ping|spin)\b")
CAPS = re.compile(r"text-transform\s*:\s*uppercase|\buppercase\b")
TRACK = re.compile(r"letter-spacing\s*:\s*0?\.\d+em|\btracking-(?:wide|wider|widest)\b")
HYPE = re.compile(r">[^<>{}]*!{2,}[^<>{}]*<|[\"'`][^\"'`\n]*!{2,}[^\"'`\n]*[\"'`]")
HEAD_EXCL = re.compile(r"<h[1-6][^>]*>[^<]*![^<]*</h[1-6]>")
BOLD_CSS = re.compile(r"font-weight\s*:\s*(?:[7-9]00|bold|bolder)")
FONT_SIZE = re.compile(r"font-size\s*:\s*([\d.]+)(px|rem)")
PURE_BW = re.compile(r"#(?:000|000000|fff|ffffff)\b", re.I)
OUTLINE_NONE = re.compile(r"outline\s*:\s*(?:none|0)\b|\boutline-none\b")
SPACING = re.compile(r"(?:^|[\s;{])(?:padding|margin|gap|row-gap|column-gap)(?:-(?:top|right|bottom|left|inline|block))?\s*:\s*([^;}{]+)")
RADIUS = re.compile(r"border-radius\s*:\s*([^;}{]+)")
IMG_NO_ALT = re.compile(r"<img\b(?![^>]*\balt\s*=)[^>]*>", re.I)
COLOR_DECL = re.compile(r"(?:^|[\s;{])(?:color|background(?:-color)?|border(?:-[a-z]+)?(?:-color)?|box-shadow|outline(?:-color)?)\s*:[^;}{]*#[0-9a-fA-F]{3,8}\b")
SPACE_OK = {0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 32, 48, 64}
RADIUS_OK = {0, 2, 4, 6, 10, 14, 20}


def rgb_to_hsl(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return h * 360, s, l

def hex_to_rgb(h):
    h = h[1:]
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h[:3])
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

def colors_in(line):
    out = []
    for m in HEX.finditer(line):
        out.append((m.group(0), *rgb_to_hsl(*hex_to_rgb(m.group(0)))))
    for m in RGB.finditer(line):
        r, g, b = (min(255, int(x)) for x in m.groups())
        out.append((m.group(0), *rgb_to_hsl(r, g, b)))
    for m in HSL.finditer(line):
        out.append((m.group(0), int(m.group(1)), int(m.group(2)) / 100, int(m.group(3)) / 100))
    return out


def audit_text(path, text, lang="en"):
    M = MSG.get(lang, MSG["en"])
    findings = []
    def add(sev, rule, ln, **kw):
        findings.append({"file": str(path), "line": ln, "severity": sev, "rule": rule, "message": M[rule].format(**kw)})
    p = Path(path)
    is_tokens = p.name.startswith("tokens")
    is_code = p.suffix in {".css", ".scss", ".html", ".jsx", ".tsx", ".vue", ".svelte"}
    backdrops = important = 0
    sizes = set()
    for i, line in enumerate(text.splitlines(), 1):
        if EMOJI.search(line):
            add("error", "emoji", i)
        if re.search(r"background-clip\s*:\s*text|bg-clip-text", line):
            add("error", "gradient-text", i)
        if re.search(r"text-shadow\s*:", line):
            add("error", "text-shadow", i)
        is_chart = "--chart-" in line
        for raw, h, s, l in colors_in(line):
            if 0.08 < l < 0.96:
                limit = 0.60 if is_chart else 0.70
                if s > limit and 0.35 < l < 0.78:
                    add("warn", "neon", i, raw=raw, s=s)
                elif 250 <= h <= 310 and s > 0.35 and not is_chart and l > 0.25:
                    add("warn", "purple", i, raw=raw)
        if re.search(r"box-shadow\s*:|filter\s*:\s*drop-shadow|drop-shadow\(", line):
            blurs = [int(b) for b in re.findall(r"\d+px\s+\d+px\s+(\d+)px", line)]
            colored = any(0.5 < s for _, _, s, l in colors_in(line) if 0.1 < l < 0.9)
            if colored or (any(b >= 24 for b in blurs) and not re.search(r"rgba?\(\s*0\s*,\s*0\s*,\s*0", line)):
                add("warn", "glow", i)
        if BOLD_CSS.search(line) or TW_BOLD.search(line):
            add("warn", "heavy-weight", i)
        if TW_NEON.search(line):
            add("warn", "tailwind-neon", i)
        if TW_ANIM.search(line):
            add("warn", "decorative-motion", i)
        if HYPE.search(line) or HEAD_EXCL.search(line):
            add("warn", "hype-copy", i)
        if CAPS.search(line) and TRACK.search(line):
            add("warn", "shouty-label", i)
        backdrops += len(re.findall(r"backdrop-filter\s*:|backdrop-blur", line))
        for m in FONT_SIZE.finditer(line):
            sizes.add(round(float(m.group(1)) * (16 if m.group(2) == "rem" else 1), 1))
        if PURE_BW.search(line) and not re.search(r"opacity|<symbol|stroke=|fill=|--surface-", line):
            add("info", "pure-bw", i)
        if OUTLINE_NONE.search(line) and not re.search(r"focus-visible|focus:ring|focus-visible:ring|box-shadow", line):
            add("warn", "no-focus-style", i)
        if is_code and re.search(r"lorem ipsum", line, re.I):
            add("warn", "lorem", i)
        if is_code and IMG_NO_ALT.search(line):
            add("warn", "img-alt", i)
        if re.search(r"transition\s*:\s*all\b|\btransition-all\b", line):
            add("info", "transition-all", i)
        important += len(re.findall(r"!important", line))
        if is_code and not is_tokens and "--" not in line.split(":")[0] and COLOR_DECL.search(line) and not re.search(r"stop-color|<symbol|<svg", line):
            add("info", "hardcoded-color", i)
        if p.suffix in {".css", ".scss", ".html"}:
            for m in SPACING.finditer(line):
                for v in re.findall(r"(?<![\w.-])(\d+(?:\.\d+)?)px", m.group(1)):
                    if float(v) not in SPACE_OK:
                        add("info", "off-scale-spacing", i, v=v)
            for m in RADIUS.finditer(line):
                for v in re.findall(r"(?<![\w.-])(\d+(?:\.\d+)?)px", m.group(1)):
                    if float(v) not in RADIUS_OK and float(v) < 100:
                        add("info", "off-scale-radius", i, v=v)
    if backdrops > 2:
        add("warn", "glass-overload", 0, n=backdrops)
    if len(sizes) > 8:
        add("info", "type-scale", 0, n=len(sizes), sizes=sorted(sizes))
    if important > 5:
        add("info", "important", 0, n=important)
    uses_system = bool(re.search(r"tokens\.css|components\.css", text))
    if is_code and re.search(r"<(?:button|a|input|select)\b|\bonClick\b", text) and not uses_system \
            and not re.search(r"focus-visible|focus:ring", text):
        add("warn", "no-focus-visible", 0)
    if is_code and re.search(r"@keyframes|animation\s*:|transition\s*:", text) and not uses_system \
            and "prefers-reduced-motion" not in text:
        add("info", "reduced-motion", 0)
    return findings


def iter_files(paths):
    for p in map(Path, paths):
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix in EXTS and not (set(f.relative_to(p).parts[:-1]) & SKIP_DIRS):
                    yield f


def main():
    argv = sys.argv[1:]
    lang = os.environ.get("UI_AUDIT_LANG", "en")
    fail_on = "error"
    args, i = [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--lang" and i + 1 < len(argv):
            lang = argv[i + 1]; i += 2; continue
        if a == "--fail-on" and i + 1 < len(argv):
            fail_on = argv[i + 1]; i += 2; continue
        if not a.startswith("--"):
            args.append(a)
        i += 1
    as_json = "--json" in argv
    if not args:
        print(__doc__)
        sys.exit(2)
    all_f = []
    for f in iter_files(args):
        try:
            all_f += audit_text(f, f.read_text(encoding="utf-8", errors="ignore"), lang)
        except OSError as e:
            print(f"skip {f}: {e}", file=sys.stderr)
    errors = sum(f["severity"] == "error" for f in all_f)
    warns = sum(f["severity"] == "warn" for f in all_f)
    infos = sum(f["severity"] == "info" for f in all_f)
    if as_json:
        print(json.dumps({"errors": errors, "warnings": warns, "info": infos, "findings": all_f}, indent=2, ensure_ascii=False))
    else:
        for f in all_f:
            loc = f"{f['file']}:{f['line']}" if f["line"] else f["file"]
            print(f"{f['severity'].upper():5} {f['rule']:<18} {loc}  {f['message']}")
        print(f"\n{errors} error(s), {warns} warning(s), {infos} info")
    sys.exit(1 if errors or (fail_on == "warn" and warns) else 0)


if __name__ == "__main__":
    main()
