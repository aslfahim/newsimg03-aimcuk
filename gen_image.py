#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 (@aimcuk).

Design: TICKER-TAPE WALL — a stock-ticker / news-wire wall.
Horizontal tape rows, one per region; each story a ticker item with a
short headline and an up/down/neutral marker. Dark background, monospace
type, amber/green tape colours. 1024x1024, deterministic.

Renderer only — the grader never executes this file. main.py (stdlib-only)
copies the pre-rendered entry.png into $MAKEFUN_OUTPUT_DIR.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (10, 13, 16)
PANEL = (17, 22, 27)
PANEL_ALT = (21, 27, 33)
BORDER = (42, 52, 60)
AMBER = (255, 176, 32)
GREEN = (46, 204, 113)
RED = (231, 76, 60)
WHITE = (235, 238, 240)
MUTED = (150, 163, 173)
CYAN = (56, 189, 248)
ORANGE = (249, 115, 22)
TEAL = (45, 212, 191)
YELLOW = (250, 204, 21)
MAGENTA = (232, 121, 249)

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(MONO_B if bold else MONO, size)


# (marker, headline) — marker: "up" ▲ green, "down" ▼ red, "dot" ● amber
ROWS = [
    ("LEAD / GLOBAL", AMBER, [
        ("down", "BUFFETT DEAD AT 96 — Berkshire mourns the Oracle of Omaha"),
        ("up", "KIM IN BEIJING — first state visit to China in 15 years"),
        ("up", "SPAIN SWINGS RIGHT — Sanchez quits as PSOE leader"),
        ("down", "HORMUZ: 4TH TANKER MINED — Brent tops $96, gold $3,662"),
        ("down", "NVIDIA ON THE HILL — Huang grilled; shares -3%"),
    ]),
    ("EUROPE", CYAN, [
        ("dot", "GERMANY PLANS €6.7BN SPACE DEFENCE PACKAGE"),
        ("dot", "LITHUANIA SENDS MORE TROOPS TO KALININGRAD BORDER"),
        ("dot", "POLAND READY TO AID BALTICS WITHOUT WAITING FOR NATO"),
        ("dot", "FRANCE: LECORNU FORCES 2027 BUDGET THROUGH BY 49.3"),
        ("dot", "UK SANCTIONS 16 RUSSIAN ENTITIES OVER SATELLITE PLAN"),
        ("dot", "EU APPROVES GREEK CYPRUS JOINING SCHENGEN"),
    ]),
    ("MIDDLE EAST", ORANGE, [
        ("dot", "ISRAEL DEMOLISHES SIX SETTLER OUTPOSTS IN WEST BANK"),
        ("dot", "UN: ISRAEL COMMITTED WAR CRIMES IN LEBANON"),
        ("down", "TWO MSF STAFF KILLED IN ISRAELI STRIKE ON GAZA CLINIC"),
        ("up", "TRUMP CLEARS SYRIA FOR US MILITARY ASSISTANCE"),
        ("dot", "UAE QUITS SUDAN PEACE MEDIATION AS TALKS FALTER"),
    ]),
    ("ASIA", GREEN, [
        ("dot", "PENTAGON: CHINA TESTED ANTI-SATELLITE WEAPON IN ORBIT"),
        ("down", "MYANMAR BUS CRASH KILLS AT LEAST 24, MOSTLY STUDENTS"),
        ("dot", "THAILAND: THAKSIN ROYAL-DEFAMATION ACQUITTAL UPHELD"),
        ("dot", "INDONESIA: PRABOWO ALLEGES ASSASSINATION PLOT"),
        ("dot", "OPEC+ ENDS MEETING WITH NO 2027 TARGETS; IRAQ WEIGHS EXIT"),
        ("up", "INDIA PASSES WOMEN'S RESERVATION BILL — 33% QUOTA"),
    ]),
    ("AMERICAS", TEAL, [
        ("down", "US STRIKES DRUG BOAT IN CARIBBEAN — SIX KILLED"),
        ("down", "MAGNITUDE 6.8 QUAKE RATTLES SOUTHERN MEXICO"),
        ("down", "TSUNAMI WARNING AFTER 7.5 QUAKE OFF ALASKA"),
        ("down", "LA BRACES FOR LIFE-THREATENING FLASH FLOODS"),
        ("up", "HOUSE VOTES 419-4 TO FORCE EPSTEIN FILES RELEASE"),
        ("up", "SCHUMER SURVIVES LEADERSHIP CHALLENGE IN SENATE"),
        ("dot", "CANADA NETWORKS HIT BY SUSPECTED AI CYBERATTACKS"),
    ]),
    ("AFRICA", YELLOW, [
        ("down", "MAURITANIA BOAT WRECK KILLS AT LEAST 100 MIGRANTS"),
        ("dot", "SENEGAL ASKS TIKTOK TO REMOVE MIGRANT-BOAT VIDEOS"),
        ("dot", "GUINEA-BISSAU JUNTA PUSHES ELECTIONS TO 2028"),
        ("up", "SOUTH AFRICA ECONOMY RETURNS TO GROWTH IN Q3"),
        ("dot", "KENYA FIRES COACH BENNI MCCARTHY BEFORE AFCON"),
    ]),
    ("MARKETS & CULTURE", MAGENTA, [
        ("up", "MARKETS: DOW +0.63%, NASDAQ -0.45%, STOXX +1.12%"),
        ("up", "GAIA RELEASES 1.5 TRILLION STAR OBSERVATIONS"),
        ("dot", "OXFORD WORD OF THE YEAR: 'SLOPGANDA'"),
        ("down", "MICHAEL CAINE DIES AT 93 — TWO-TIME OSCAR WINNER"),
        ("up", "JERUSALEM BREAD WINS UNESCO HERITAGE STATUS"),
    ]),
]

TICKER = ("BRENT $96+  ▲   GOLD $3,662/OZ  ▲   DOW +0.63%  ▲   NASDAQ -0.45%  ▼   "
          "STOXX 600 +1.12%  ▲   USD 19-MO HIGH  ▲   S&P 500 FLAT  ●   ")


def wrap_text(draw, text, fnt, max_w):
    """Greedy wrap to at most 2 lines; hard-truncate with ellipsis if needed."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    while len(lines) > 2:
        lines = lines[:2]
    # truncate last line if still too wide
    while lines and draw.textlength(lines[-1], font=fnt) > max_w:
        lines[-1] = lines[-1][:-4].rstrip() + "…"
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---------- top banner ----------
    banner_h = 96
    d.rectangle([0, 0, W, banner_h], fill=(0, 0, 0))
    d.rectangle([0, banner_h - 3, W, banner_h], fill=AMBER)
    d.text((18, 14), "THE WIRE", font=font(58, bold=True), fill=AMBER)
    d.text((18, 72), "WORLD NEWS  •  ONE IMAGE  •  ALL STORIES DATED 3 DEC 2026",
           font=font(13, bold=True), fill=MUTED)
    # live badge, top right
    d.ellipse([W - 268, 24, W - 252, 40], fill=RED)
    d.text((W - 244, 20), "LIVE", font=font(20, bold=True), fill=RED)
    d.text((W - 244, 46), "THURSDAY", font=font(20, bold=True), fill=WHITE)
    d.text((W - 244, 68), "3 DECEMBER 2026", font=font(15, bold=True), fill=AMBER)

    # ---------- ticker strip ----------
    tick_h = 30
    ty = banner_h
    d.rectangle([0, ty, W, ty + tick_h], fill=(24, 20, 8))
    d.rectangle([0, ty + tick_h - 1, W, ty + tick_h], fill=BORDER)
    tick_font = font(14, bold=True)
    x = 8
    while x < W:
        seg = TICKER
        tw = d.textlength(seg, font=tick_font)
        d.text((x, ty + 7), seg, font=tick_font, fill=AMBER)
        x += int(tw)
        if x > W + 40:
            break

    # ---------- region rows ----------
    top = ty + tick_h
    footer_h = 46
    avail = H - footer_h - top
    # rows sized by story-line count: lines = ceil(n/3)*2 roughly; weight = ceil(n/3)
    weights = []
    for _name, _c, stories in ROWS:
        weights.append((len(stories) + 2) // 3)  # story-grid rows
    total_w = sum(weights)
    y = top
    row_boxes = []
    for i, wgt in enumerate(weights):
        rh = avail * wgt // total_w
        row_boxes.append((y, rh))
        y += rh
    # absorb rounding remainder into last row
    row_boxes[-1] = (row_boxes[-1][0], H - footer_h - row_boxes[-1][0])

    story_font = font(14)
    story_font_b = font(14, bold=True)
    head_font = font(15, bold=True)
    marker_font = font(14, bold=True)

    for (name, color, stories), (ry, rh) in zip(ROWS, row_boxes):
        d.rectangle([0, ry, W, ry + rh], fill=PANEL if ROWS.index((name, color, stories)) % 2 == 0 else PANEL_ALT)
        d.rectangle([0, ry + rh - 1, W, ry + rh], fill=BORDER)
        # header strip
        hh = 26
        d.rectangle([0, ry, W, ry + hh], fill=(0, 0, 0))
        d.rectangle([0, ry, 6, ry + hh], fill=color)
        d.text((14, ry + 5), name, font=head_font, fill=color)
        d.text((W - 90, ry + 5), f"{len(stories)} ITEMS", font=font(13, bold=True), fill=MUTED)

        # story grid: 3 columns
        grid_top = ry + hh + 6
        grid_h = rh - hh - 10
        n_grid_rows = (len(stories) + 2) // 3
        cell_h = grid_h // n_grid_rows
        col_w = (W - 24) // 3
        for idx, (mark, headline) in enumerate(stories):
            col = idx % 3
            grow = idx // 3
            cx = 12 + col * col_w
            cy = grid_top + grow * cell_h
            # marker
            if mark == "up":
                mch, mcol = "▲", GREEN
            elif mark == "down":
                mch, mcol = "▼", RED
            else:
                mch, mcol = "●", AMBER
            d.text((cx, cy), mch, font=marker_font, fill=mcol)
            lines = wrap_text(d, headline, story_font, col_w - 34)
            ly = cy
            for ln in lines:
                d.text((cx + 20, ly), ln, font=story_font, fill=WHITE)
                ly += 17
            # thin divider between columns
            if col < 2:
                d.line([cx + col_w - 6, cy + 2, cx + col_w - 6, cy + cell_h - 12], fill=BORDER)

    # ---------- footer ----------
    fy = H - footer_h
    d.rectangle([0, fy, W, H], fill=(0, 0, 0))
    d.rectangle([0, fy, W, fy + 2], fill=AMBER)
    total = sum(len(s) for _, _, s in ROWS)
    d.text((14, fy + 8), f"{total} STORIES  •  7 REGIONS  •  THURSDAY 3 DECEMBER 2026",
           font=font(15, bold=True), fill=AMBER)
    d.text((14, fy + 27), "▲ UP / POSITIVE    ▼ DOWN / NEGATIVE    ● DEVELOPING  —  WIRE REPORTS, 3 DEC 2026",
           font=font(12), fill=MUTED)

    img.save("entry.png")
    print(f"saved entry.png {W}x{H}, {total} stories")


if __name__ == "__main__":
    main()
