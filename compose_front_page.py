#!/usr/bin/env python3
"""Compose the front page for Friday 27 November 2026.

Reads the six-panel AI illustration poster made for this entry and lays
out a newspaper front page: masthead, one lead story, three pictured
stories, two more pictured stories, and a six-item brief strip, for a
total of twelve stories from six regions. Everything is drawn with
Pillow; the output is deterministic (no randomness, no timestamps).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
POSTER = Path.home() / "workspace" / "makefun" / "news-image-20261127-poster" / "poster.png"
OUT = HERE / "entry.png"

PAGE = 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RULE = (26, 26, 26)
RED = (178, 34, 34)
GREY = (96, 96, 96)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)  # noqa: E731
SANS_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


# Panel bounds measured on the 1280x1920 poster (white gutters excluded).
PANELS = {
    "gulf": (27, 27, 622, 624),
    "blacksea": (656, 27, 1252, 624),
    "storm": (27, 659, 622, 1263),
    "madrid": (656, 659, 1252, 1263),
    "court": (27, 1293, 622, 1890),
    "clinic": (656, 1293, 1252, 1890),
}


def crop_to(poster, box, width, height):
    """Centre-crop a poster panel to the target aspect, then resize."""
    region = poster.crop(box)
    target = width / height
    w, h = region.size
    if w / h > target:
        new_w = int(h * target)
        left = (w - new_w) // 2
        region = region.crop((left, 0, left + new_w, h))
    else:
        new_h = int(w / target)
        top = (h - new_h) // 2
        region = region.crop((0, top, w, top + new_h))
    return region.resize((width, height), Image.LANCZOS)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    poster = Image.open(POSTER).convert("RGB")
    page = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(page)

    # ---- Masthead -------------------------------------------------------
    title = "THE DAILY WORLD"
    title_font = SERIF_BOLD(56)
    tw = draw.textlength(title, font=title_font)
    draw.text(((PAGE - tw) / 2, 22), title, font=title_font, fill=INK)
    badge = "27 NOV 2026"
    badge_font = SANS_BOLD(19)
    bw = draw.textlength(badge, font=badge_font) + 26
    draw.rounded_rectangle((PAGE - 28 - bw, 34, PAGE - 28, 34 + 36),
                           radius=5, fill=RED)
    draw.text((PAGE - 28 - bw + 13, 41), badge, font=badge_font,
              fill=(255, 255, 255))
    draw.line((28, 96, PAGE - 28, 96), fill=RULE, width=3)
    draw.line((28, 101, PAGE - 28, 101), fill=RULE, width=1)

    dateline = "FRIDAY, 27 NOVEMBER 2026"
    date_font = SANS_BOLD(21)
    dw = draw.textlength(dateline, font=date_font)
    draw.text(((PAGE - dw) / 2, 110), dateline, font=date_font, fill=INK)

    # ---- Lead story -----------------------------------------------------
    lead_img = crop_to(poster, PANELS["gulf"], 480, 300)
    page.paste(lead_img, (28, 140))
    draw.rectangle((28, 140, 28 + 480, 140 + 300), outline=RULE, width=1)
    lx = 528
    draw.text((lx, 140), "LEAD  ·  GULF OF OMAN", font=SANS_BOLD(14), fill=RED)
    head = wrap(draw, "U.S. jet disables ship running Iran blockade",
                SERIF_BOLD(30), 468)
    assert len(head) <= 2, head
    draw_lines(draw, head, lx, 164, SERIF_BOLD(30), INK, 36)
    body = wrap(draw,
                "A U.S. military aircraft fired precision munitions at the stern "
                "of the Palau-flagged bulk carrier Pacific Archer in the Gulf of "
                "Oman on Thursday, disabling its propulsion after the crew "
                "ignored repeated warnings, U.S. Central Command said on Friday. "
                "The ship had left the Iranian port of Bandar Abbas. The "
                "civilian crew was unharmed. It is the 15th vessel the U.S. has "
                "disabled since the blockade began in April.",
                SERIF(15), 468)
    assert len(body) <= 7, body
    end = draw_lines(draw, body, lx, 248, SERIF(15), INK, 20)
    assert end <= 408, end
    draw.text((lx, 412), "U.S. Central Command  ·  AP  ·  Reuters",
              font=SANS(12), fill=GREY)

    draw.line((28, 452, PAGE - 28, 452), fill=RULE, width=1)

    # ---- Three pictured stories ----------------------------------------
    mid = [
        ("blacksea", "KYIV, UKRAINE",
         "Zelensky calls Trump's Putin 'friendship' strange",
         "Zelensky told the BBC it was 'strange' for Trump to call Putin "
         "'my friend'. Kyiv also offered a Black Sea ceasefire to protect "
         "grain exports; Moscow has yet to reply.",
         "BBC  ·  Al Jazeera  ·  Reuters"),
        ("storm", "UNITED STATES",
         "Thanksgiving storm leaves 440,000 still without power",
         "Outages peaked above 900,000 on Thursday as a nor'easter lashed "
         "the East Coast. By Friday afternoon 440,000 were still dark, and "
         "New York moved its 100th Macy's parade to Saturday — a first.",
         "AP  ·  CBS News"),
        ("madrid", "SPAIN",
         "Spain votes Sunday as right leads polls",
         "Spaniards vote Sunday in a snap election that could end eight "
         "years of Socialist rule. The People's Party leads most polls but "
         "may need Vox for a majority; Sánchez made his final pitch Friday.",
         "BBC  ·  AP"),
    ]
    col_w, col_gap = 316, 10
    for i, (key, kicker, headline, text, source) in enumerate(mid):
        x = 28 + i * (col_w + col_gap)
        img = crop_to(poster, PANELS[key], col_w, 168)
        page.paste(img, (x, 466))
        draw.rectangle((x, 466, x + col_w, 466 + 168), outline=RULE, width=1)
        draw.text((x, 642), kicker, font=SANS_BOLD(12), fill=RED)
        lines = wrap(draw, headline, SERIF_BOLD(17), col_w)
        assert len(lines) <= 2, lines
        draw_lines(draw, lines, x, 662, SERIF_BOLD(17), INK, 20)
        blines = wrap(draw, text, SERIF(13), col_w)
        assert len(blines) <= 5, blines
        end = draw_lines(draw, blines, x, 706, SERIF(13), INK, 16)
        assert end <= 790, end
        draw.text((x, 792), source, font=SANS(11), fill=GREY)

    draw.line((28, 806, PAGE - 28, 806), fill=RULE, width=1)

    # ---- Two pictured stories ------------------------------------------
    low = [
        ("court", "KENYA",
         "Kenya cult leader guilty over 123 more deaths",
         "Mackenzie was convicted of manslaughter over 123 followers "
         "ordered to fast to death in Shakahola. He already serves 200 "
         "years for murdering 191 people, nearly all children.",
         "BBC  ·  Reuters  ·  AP"),
        ("clinic", "GAZA",
         "Israeli strikes kill four in Gaza; two MSF staff dead",
         "Israeli strikes killed at least four Palestinians in Gaza on "
         "Friday. Doctors Without Borders said two of its staff died when "
         "a clinic was hit. Hamas said its leader's son survived a strike.",
         "Al Jazeera  ·  AP"),
    ]
    for i, (key, kicker, headline, text, source) in enumerate(low):
        x = 28 + i * 488
        img = crop_to(poster, PANELS[key], 150, 100)
        page.paste(img, (x, 820))
        draw.rectangle((x, 820, x + 150, 820 + 100), outline=RULE, width=1)
        tx = x + 162
        draw.text((tx, 820), kicker, font=SANS_BOLD(12), fill=RED)
        lines = wrap(draw, headline, SERIF_BOLD(16), 316)
        assert len(lines) <= 2, lines
        draw_lines(draw, lines, tx, 838, SERIF_BOLD(16), INK, 20)
        blines = wrap(draw, text, SERIF(12), 316)
        assert len(blines) <= 4, blines
        end = draw_lines(draw, blines, tx, 880, SERIF(12), INK, 15)
        assert end <= 944, end
        draw.text((tx, 946), source, font=SANS(11), fill=GREY)

    draw.line((28, 960, PAGE - 28, 960), fill=RULE, width=1)

    # ---- Brief strip -----------------------------------------------------
    draw.text((28, 970), "ALSO ON FRIDAY", font=SANS_BOLD(13), fill=RED)
    briefs = [
        ("CONGO", "Ebola passes 12,000 cases; 5,904 dead."),
        ("BRUSSELS", "No EU budget deal; Ukraine loan waits."),
        ("CANADA", "Top court upholds most of Quebec Bill 21."),
        ("NEW ZEALAND", "Luxon coalition one seat short."),
        ("KUWAIT", "Drone strike kills two Italians; Iran blamed."),
        ("FRANCE", "INSEE: Q3 GDP −0.2%; France in recession."),
    ]
    for i, (tag, text) in enumerate(briefs):
        col = i % 3
        row = i // 3
        x = 28 + col * 326
        y = 990 + row * 16
        label = tag + " — "
        draw.text((x, y), label, font=SANS_BOLD(11), fill=INK)
        tw = draw.textlength(label, font=SANS_BOLD(11))
        draw.text((x + tw, y), text, font=SANS(11), fill=INK)

    page.save(OUT, optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
