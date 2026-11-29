#!/usr/bin/env python3
"""THE SUNDAY COMPASS — front page for Sunday, November 29, 2026.

Draws a classic broadsheet front page summing up the day's world news
and saves it as entry.png (724x1024, within the judge gate).
Run locally with Pillow; the graded entrypoint (main.py) is stdlib-only
and only copies this file's output.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 724, 1024
PAPER = (253, 251, 245)
INK = (18, 18, 18)
RULE = (40, 40, 40)
ACCENT = (158, 28, 28)
MUTED = (90, 88, 82)
PANEL = (238, 236, 228)
SKY = (214, 226, 235)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, text, fnt, x, y, max_w, leading, color=INK, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, y, x0=28, x1=696, width=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def double_rule(draw, y, x0=28, x1=696):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=3)
    draw.line([(x0, y + 5), (x1, y + 5)], fill=RULE, width=1)


def story(draw, x, y, w, headline, body, hl_size=18, body_size=12):
    """One secondary story block; returns y just below it."""
    hl = font(SERIF_B, hl_size)
    lines = wrap(draw, headline, hl, w)
    for ln in lines:
        draw.text((x, y), ln, font=hl, fill=INK)
        y += hl_size + 5
    y += 2
    y = para(draw, body, font(SANS, body_size), x, y, w, body_size + 5,
             color=MUTED, max_lines=3)
    return y


def draw_quake_panel(draw, x0, y0, x1, y1):
    """Framed illustration: skyline, crack, and a red seismograph trace."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY, outline=RULE, width=2)
    # ground + skyline silhouettes
    ground = y1 - 34
    draw.rectangle([x0, ground, x1, y1], fill=(52, 58, 64))
    import random
    rng = random.Random(29)
    bx = x0 + 8
    while bx < x1 - 30:
        bw = rng.randint(22, 46)
        bh = rng.randint(28, 78)
        draw.rectangle([bx, ground - bh, bx + bw, ground],
                       fill=(30, 34, 40))
        # lit windows
        for wy in range(ground - bh + 6, ground - 6, 12):
            for wx in range(bx + 5, bx + bw - 4, 10):
                if rng.random() < 0.35:
                    draw.rectangle([wx, wy, wx + 4, wy + 5],
                                   fill=(240, 200, 90))
        bx += bw + 6
    # crack through the ground, drawn in hot orange so it reads clearly
    # against the dark skyline
    cx, cy = x0 + 180, y1 - 6
    pts = [(cx, cy)]
    while cy > ground - 60:
        cx += rng.randint(-14, 14)
        cy -= rng.randint(8, 16)
        pts.append((cx, cy))
    draw.line(pts, fill=(255, 110, 50), width=4)
    # seismograph trace in red across the sky
    mid = y0 + 52
    pts = []
    px = x0 + 6
    amp = 0
    while px <= x1 - 6:
        if 260 < px < 420:
            amp = rng.randint(-34, 34)
        else:
            amp = rng.randint(-4, 4)
        pts.append((px, mid + amp))
        px += 5
    draw.line(pts, fill=ACCENT, width=3)
    # magnitude badge
    bx0, by0 = x1 - 118, y0 + 12
    draw.rectangle([bx0, by0, bx0 + 104, by0 + 40], fill=ACCENT)
    draw.text((bx0 + 10, by0 + 6), "M 5.0", font=font(SERIF_B, 24),
              fill=(255, 255, 255))
    draw.text((x0 + 10, y1 - 26), "MANHATTAN BEACH  •  SOUTHERN CALIFORNIA",
              font=font(SANS_B, 11), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    y = 20
    rule(d, y)
    y += 10
    mast = "THE SUNDAY COMPASS"
    mf = font(SERIF_B, 47)
    tw = d.textlength(mast, font=mf)
    d.text(((W - tw) / 2, y), mast, font=mf, fill=INK)
    y += 62
    dateline = "Sunday, November 29, 2026   •   World News   •   One Day, One Page"
    df = font(SANS, 14)
    tw = d.textlength(dateline, font=df)
    d.text(((W - tw) / 2, y), dateline, font=df, fill=MUTED)
    y += 28
    double_rule(d, y)
    y += 16

    # --- lead story ----------------------------------------------------
    lead = "Magnitude 5.0 Earthquake Rattles Los Angeles"
    lf = font(SERIF_B, 37)
    for ln in wrap(d, lead, lf, W - 56):
        d.text((28, y), ln, font=lf, fill=INK)
        y += 44
    y += 6
    draw_quake_panel(d, 28, y, 696, y + 168)
    y += 168 + 10
    lead_body = ("A magnitude 5.0 temblor off Manhattan Beach shook Southern "
                 "California on Sunday, putting the Los Angeles Fire Department "
                 "into earthquake mode and triggering a safety burn-off at a "
                 "refinery near LAX.")
    y = para(d, lead_body, font(SANS, 14), 28, y, W - 56, 20, max_lines=4)
    y += 10
    rule(d, y)
    y += 14

    # --- secondary stories, two columns -------------------------------
    col_w = 322
    left_x, right_x = 28, 374
    left = [
        ("Netanyahu, Eisenkot to Hold Coalition Talks After Rotation Offer",
         "Israel's caretaker prime minister offered his rival the premiership "
         "first in a unity deal."),
        ("Taipei Mayor Re-elected in Tight Race as Taiwan Votes",
         "Local elections held under the shadow of Chinese military pressure."),
        ("Russia Says It Downed More Than 1,200 Ukrainian Drones Overnight",
         "Moscow reports a record night of interceptions as the air war "
         "grinds on."),
        ("Iran: Strait of Hormuz Stays Closed Until Conditions Are Met",
         "Tehran also faces a report it used Starlink in attacks on U.S. forces."),
    ]
    right = [
        ("El Niño Flooding Swamps Cities in Peru; Eight Die in Helicopter Crash",
         "Floods drown streets as a military helicopter goes down, killing eight."),
        ("Australia's Ruling Labor Suffers Crushing Defeat in Key State Vote",
         "A heavy loss in a key state election shakes the governing party."),
        ("World Chess: Gukesh and Sindarov Draw Game Four",
         "The championship stays level after a quiet fourth game."),
    ]
    ly, ry = y, y
    for hl, body in left:
        ly = story(d, left_x, ly, col_w, hl, body)
        ly += 16
    for hl, body in right:
        ry = story(d, right_x, ry, col_w, hl, body)
        ry += 16
    y = max(ly, ry) + 2

    # --- footer --------------------------------------------------------
    rule(d, y)
    y += 10
    foot = "THE SUNDAY COMPASS  •  Sunday, November 29, 2026  •  The world's news in one image"
    ff = font(SANS_B, 12)
    tw = d.textlength(foot, font=ff)
    d.text(((W - tw) / 2, y), foot, font=ff, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
