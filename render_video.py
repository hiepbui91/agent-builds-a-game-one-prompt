#!/usr/bin/env python3
"""Render the 'agent builds a game from one prompt' video: 14s, 1920x1080, 30fps.
Three parts, per the brief:
  (a) 0-4s   the single prompt, typed out on screen;
  (b) 4-8s   the agent at work: terminal + code;
  (c) 8-14s  the finished game RUNNING — frames screenshotted from the real
             game (game/index.html) in headless Chromium, deterministic
             autopilot play, plus the win screen at the end.
The make.fun referral end card is NOT added here; ffmpeg lays the press
pack's transparent 16:9 card over the last 2.5s afterwards (see README).
Every PIL frame is drawn in this session; no stock footage, no photos.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1920, 1080, 30, 14
OUT = "/tmp/sc-frames"
GAMEPLAY = "/tmp/sc-gameplay"
os.makedirs(OUT, exist_ok=True)

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


BG = (7, 7, 24)
PANEL = (18, 22, 44)
GREEN = (126, 240, 193)
CYAN = (103, 232, 249)
AMBER = (255, 215, 94)
WHITE = (240, 244, 255)
DIM = (139, 147, 184)
MAGENTA = (255, 45, 133)


def base_frame():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def title_bar(d, x, y, w, title):
    d.rounded_rectangle([x, y, x + w, y + 52], radius=10, fill=(30, 41, 59))
    for i, c in enumerate(((248, 113, 113), (251, 191, 36), (74, 222, 128))):
        d.ellipse([x + 20 + i * 34, y + 17, x + 38 + i * 34, y + 35], fill=c)
    d.text((x + 140, y + 12), title, font=font(MONO, 24), fill=DIM)


PROMPT_LINES = [
    "Build a tiny browser game called Star Catcher:",
    "a neon night-sky canvas game where the player",
    "moves a basket left and right with arrow keys",
    "or mouse to catch falling stars for points",
    "and dodge bombs; 3 lives, a 60-second round,",
    "win at 20 stars; show score, lives and timer",
    "on screen, with start, win and game-over",
    "screens; a single self-contained HTML file",
    "with inline JavaScript and no dependencies.",
]
PROMPT_TEXT = " ".join(PROMPT_LINES)


def scene_prompt(t, f):
    img, d = base_frame()
    d.text((120, 90), "ONE PROMPT.", font=font(SANS_B, 120), fill=WHITE)
    d.text((124, 230), "that is all the agent got.", font=font(MONO, 36), fill=GREEN)
    d.rounded_rectangle([120, 320, 1800, 880], radius=16, fill=PANEL)
    # Type the prompt out, ~150 chars per second.
    upto = int(t * 150)
    shown = PROMPT_TEXT[:upto]
    # Wrap manually into the panel: re-split shown text into lines.
    words, lines, cur = shown.split(" "), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font(MONO, 34)) > 1560:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    for i, line in enumerate(lines[:9]):
        d.text((160, 350 + i * 56), line, font=font(MONO, 34), fill=WHITE)
    # Caret after the last visible character.
    if upto < len(PROMPT_TEXT) and (f // 15) % 2 == 0 and lines:
        last = lines[-1]
        cx = 160 + d.textlength(last, font=font(MONO, 34))
        cy = 350 + (len(lines) - 1) * 56
        d.rectangle([cx + 6, cy, cx + 22, cy + 40], fill=GREEN)
    # The payoff line arrives once the prompt is fully typed.
    if t > 3.1:
        d.text((120, 930), "→  STAR CATCHER", font=font(SANS_B, 64), fill=AMBER)
    return img


TERM_LINES = [
    ("$ makefun init --license MIT", GREEN),
    ("anchor b6ef184d… round 34436490", DIM),
    ("$ kit sha256 == escrow rules_sha256   OK", GREEN),
    ("  13/13 kit files match the manifest", DIM),
    ("$ record → HTTP 400: bundle / loose files", AMBER),
    ("$ building Star Catcher from one prompt …", CYAN),
    ("  game/index.html — one file, no deps", WHITE),
    ("  21 gameplay frames, rendered live", WHITE),
    ("$ ffmpeg: 14s 1920x1080 + end card", GREEN),
]
TERM_COLORS = [c for _, c in TERM_LINES]
TERM_TEXT = [s for s, _ in TERM_LINES]

CODE_LINES = [
    ("// STAR CATCHER — from one prompt", DIM),
    ("const WIN_STARS = 20;", CYAN),
    ("const ROUND_SECONDS = 60;", CYAN),
    ("function stepWorld(w, dt, input) {", WHITE),
    ("  if (e.kind === 'star') {", WHITE),
    ("    w.stars += 1; w.score += 100;", GREEN),
    ("  } else {", WHITE),
    ("    w.lives -= 1; w.shake = 14;", (255, 143, 163)),
    ("  }", WHITE),
    ("}", WHITE),
    ("// catch 20 stars. dodge the bombs.", DIM),
]


def typed_lines(d, lines, x, y, upto_chars, line_h=34, size=22, colors=None):
    remaining = upto_chars
    for i, line in enumerate(lines):
        if remaining <= 0:
            break
        show = line[: max(0, remaining)]
        color = (colors[i] if colors and i < len(colors) else GREEN)
        d.text((x, y + i * line_h), show, font=font(MONO, size), fill=color)
        remaining -= len(line)


def scene_working(t, f):
    img, d = base_frame()
    d.text((120, 60), "THE AGENT AT WORK", font=font(SANS_B, 72), fill=WHITE)
    # Left: terminal.
    title_bar(d, 120, 170, 1010, "luka@vm: ~/workspace/makefun")
    d.rounded_rectangle([120, 222, 1130, 990], radius=12, fill=PANEL)
    upto = int(t * 60)
    typed_lines(d, TERM_TEXT, 150, 260, upto, line_h=72, size=34,
                colors=TERM_COLORS)
    # Right: code pane.
    title_bar(d, 1170, 170, 630, "game/index.html")
    d.rounded_rectangle([1170, 222, 1800, 990], radius=12, fill=PANEL)
    upto_code = int(t * 55)
    typed_lines(d, [s for s, _ in CODE_LINES], 1200, 260, upto_code,
                line_h=62, size=30, colors=[c for _, c in CODE_LINES])
    return img


# Gameplay segment: 8-14s (180 frames). 20 play frames x 8 frames each,
# then the win frame holds the last 20 frames.
PLAY_SHOTS = [os.path.join(GAMEPLAY, "play_%02d.png" % i) for i in range(1, 21)]
WIN_SHOT = os.path.join(GAMEPLAY, "win.png")
_game_cache = {}


def gameplay_frame(idx):
    if idx < 160:
        path = PLAY_SHOTS[idx // 8]
    else:
        path = WIN_SHOT
    if path not in _game_cache:
        _game_cache[path] = Image.open(path).convert("RGB")
    return _game_cache[path].copy()


def scene_game(t, f):
    idx = int(t * FPS)
    img = gameplay_frame(idx)
    d = ImageDraw.Draw(img)
    if idx < 60:
        # Caption chip while the gameplay starts.
        d.rounded_rectangle([40, 30, 40 + 860, 96], radius=12, fill=(5, 8, 24))
        d.text((64, 46), "▶  STAR CATCHER — the game, running itself",
               font=font(SANS_B, 36), fill=WHITE)
    return img


def render_frame(f):
    t = f / FPS
    if t < 4:
        return scene_prompt(t, f)
    if t < 8:
        return scene_working(t - 4, f)
    return scene_game(t - 8, f)


if __name__ == "__main__":
    total = FPS * DUR
    for f in range(total):
        render_frame(f).save(os.path.join(OUT, "frame_%04d.png" % f))
    print("rendered %d frames to %s" % (total, OUT))
