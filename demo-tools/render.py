"""Render the synthetic sample run as walkthrough PNGs and a captioned MP4 (no audio).
Generic chat styling, not any real product's interface."""
import sys, json, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 24
F = "/usr/share/fonts/opentype/inter/"
font = ImageFont.truetype(F + "Inter-Regular.otf", 21)
fontb = ImageFont.truetype(F + "Inter-SemiBold.otf", 21)
small = ImageFont.truetype(F + "Inter-Medium.otf", 16)
cap = ImageFont.truetype(F + "Inter-SemiBold.otf", 28)
big = ImageFont.truetype(F + "InterDisplay-SemiBold.otf", 52)
mid = ImageFont.truetype(F + "Inter-Regular.otf", 26)

BG = (244, 241, 236); PANEL = (255, 255, 255); LINE = (225, 220, 212)
INK = (34, 38, 46); MUTED = (110, 112, 120); ACCENT = (45, 88, 140)
YOU = (45, 88, 140); AIBG = (247, 245, 241); CAPBG = (28, 32, 40)
PX0, PX1 = 200, 1080          # chat panel x range
TOP, BOT = 92, 640            # message area y range
BW = 650                      # max bubble text width

chat = json.loads(pathlib.Path(sys.argv[1]).read_text())
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)


def wrap(text, f, width):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(" "), ""
        for w in words:
            t = (cur + " " + w).strip()
            if f.getlength(t) <= width: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines


def bubble_size(m, text):
    if m["speaker"] == "file":
        return int(font.getlength(text)) + 90, 52
    lines = wrap(text, font, BW)
    w = max(font.getlength(l) for l in lines) + 36
    return int(w), len(lines) * 29 + 24


def draw_bubble(d, m, text, y, alpha=1.0):
    w, h = bubble_size(m, text)
    def mix(c, base=PANEL): return tuple(int(base[i] + (c[i] - base[i]) * alpha) for i in range(3))
    if m["speaker"] == "you":
        x = PX1 - 24 - w
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=mix(YOU))
        for i, l in enumerate(wrap(text, font, BW)):
            d.text((x + 18, y + 12 + i * 29), l, font=font, fill=mix((255, 255, 255)))
    elif m["speaker"] == "ai":
        x = PX0 + 64
        d.ellipse([PX0 + 20, y + 2, PX0 + 52, y + 34], fill=mix(ACCENT))
        d.text((PX0 + 36, y + 18), "AI", font=small, fill=mix((255, 255, 255)), anchor="mm")
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=mix(AIBG), outline=mix(LINE))
        for i, l in enumerate(wrap(text, font, BW)):
            d.text((x + 18, y + 12 + i * 29), l, font=font, fill=mix(INK))
    else:
        x = PX1 - 24 - w
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=mix((255, 255, 255)), outline=mix(ACCENT), width=2)
        d.rounded_rectangle([x + 14, y + 12, x + 40, y + 40], 4, fill=mix((220, 230, 242)))
        d.line([x + 20, y + 22, x + 34, y + 22], fill=mix(ACCENT), width=2)
        d.line([x + 20, y + 29, x + 34, y + 29], fill=mix(ACCENT), width=2)
        d.text((x + 54, y + 14), text, font=font, fill=mix(INK))
    return h


def frame(msgs, partial=None, alpha=1.0, caption=""):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rounded_rectangle([PX0, 20, PX1, BOT + 8], 22, fill=PANEL, outline=LINE)
    d.text((PX0 + 28, 40), "Performance Review Helper", font=fontb, fill=INK)
    d.text((PX1 - 28, 44), "synthetic demo data", font=small, fill=MUTED, anchor="ra")
    d.line([PX0, 80, PX1, 80], fill=LINE)
    items = [(m, m["text"], 1.0) for m in msgs]
    if partial is not None: items[-1] = (msgs[-1], partial, alpha)
    hs = [bubble_size(m, t)[1] for m, t, _ in items]
    total = sum(hs) + 18 * len(hs)
    y = min(TOP, BOT - total)
    layer = Image.new("RGB", (W, H), PANEL); ld = ImageDraw.Draw(layer)
    for (m, t, a), h in zip(items, hs):
        draw_bubble(ld, m, t, y, a); y += h + 18
    im.paste(layer.crop((PX0 + 2, 82, PX1 - 2, BOT + 4)), (PX0 + 2, 82))
    d.rectangle([0, H - 72, W, H], fill=CAPBG)
    d.text((W // 2, H - 36), caption, font=cap, fill=(255, 255, 255), anchor="mm")
    return im


def card(lines):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    y = H // 2 - 30 * len(lines)
    for f, t, c in lines:
        d.text((W // 2, y), t, font=f, fill=c, anchor="mm"); y += 70 if f is big else 48
    return im


# --- video ---
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                       "-crf", "23", "-preset", "medium", "-movflags", "+faststart", str(out / "performance-review-demo.mp4")],
                      stdin=subprocess.PIPE)
def emit(im, n):
    b = im.tobytes()
    for _ in range(n): ff.stdin.write(b)

intro = card([(big, "Performance Review Helper", INK),
              (mid, "Can you remember everything you accomplished this year?", MUTED),
              (small, "A free skill for Claude, Copilot, Gemini or any AI assistant. Synthetic demo data.", MUTED)])
emit(intro, FPS * 4)
shown = []
for m in chat:
    shown.append(m)
    if m["speaker"] == "ai":
        t = m["text"]; step = 3
        for k in range(0, len(t), step):
            emit(frame(shown, t[:k], 1.0, m["caption"]), 1)
        hold = 1.6 + len(t) / 45
    else:
        for k in range(1, 7):
            emit(frame(shown, m["text"], k / 6, m["caption"]), 1)
        hold = 1.4
    emit(frame(shown, None, 1.0, m["caption"]), int(FPS * hold))
outro = card([(big, "Free, open source, collects nothing", INK),
              (mid, "github.com/nlr2000/performance-review-skill", ACCENT),
              (small, "MIT license. Everything in this demo is invented.", MUTED)])
emit(outro, FPS * 5)
ff.stdin.close(); ff.wait()

# --- walkthrough screenshots ---
picks = [int(x) for x in sys.argv[3].split(",")]
steps = []
for n, i in enumerate(picks, 1):
    fr = frame(chat[:i + 1], None, 1.0, chat[i]["caption"])
    name = f"step-{n:02d}.png"; fr.save(out / name, optimize=True)
    steps.append({"file": name, "caption": chat[i]["caption"]})
(out / "walkthrough.json").write_text(json.dumps(steps, indent=1))
intro.save(out / "poster.png", optimize=True)
print("done", ff.returncode)
