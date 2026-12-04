"""Optional Pillow-based source renderer for the committed entry.png."""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1024
HEIGHT = 1024

INK = "#17283B"
PAPER = "#F5F1E8"
WHITE = "#FFFEFA"
MUTED = "#65717A"
RULE = "#D9D3C7"
RED = "#C94B3C"
BLUE = "#3D68A5"
TEAL = "#277F78"
GOLD = "#A96A20"
VIOLET = "#77569A"
GREEN = "#4D7B53"

FONT_PATHS = {
    "regular": (
        r"C:\Windows\Fonts\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ),
    "bold": (
        r"C:\Windows\Fonts\arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    ),
}

STORIES = (
    ("BLACK SEA / GLOBAL TRADE", "SHIPPING ATTACKS THREATEN GLOBAL FOOD SUPPLY", "NYT", TEAL),
    ("MIDDLE EAST / IRAQ", "IRAQIS SEEKING WORK END UP FIGHTING IN UKRAINE", "NPR", GOLD),
    ("EAST ASIA / CHINA", "HUANG SAYS AI CHIPS WERE SMUGGLED TO CHINA", "BBC", VIOLET),
    ("OCEANIA / AUSTRALIA", "COURT RULES WOOLWORTHS USED FAKE DISCOUNTS", "BBC", RED),
    ("NORTH AMERICA / NEW YORK", "NYC VOTES TO PHASE OUT FAST E-BIKES", "BBC", BLUE),
    ("EUROPE / IRELAND", "TUAM DIG FINDS 21 MORE INFANT REMAINS", "BBC", GOLD),
    ("EUROPE / NORWAY", "NOBEL PEACE CHAIR LOSES SECOND-TERM BID", "NPR / AP", VIOLET),
    ("NORTH AMERICA / CANADA", "CARNEY DROPS CANADA'S 2030 CLIMATE TARGET", "BBC / GUARDIAN", GREEN),
    ("SOUTH AMERICA / VENEZUELA", "EXILED OPPOSITION LEADER RETURNS HOME", "BBC / NPR", GREEN),
    ("EAST ASIA / HONG KONG", "CHOI MURDER CASE: THREE FAMILY MEMBERS CONVICTED", "BBC", RED),
    ("EAST AFRICA / KENYA", "RESERVE HEAD ARRESTED; 17 RHINOS DEAD THIS YEAR", "GUARDIAN", GOLD),
    ("GLOBAL / WEALTH", "BILLIONAIRE WEALTH NEARS $20 TRILLION", "BBC / UBS", TEAL),
)


FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def load_font(kind, size):
    cache_key = (kind, size)
    if cache_key in FONT_CACHE:
        return FONT_CACHE[cache_key]

    for path in FONT_PATHS[kind]:
        if Path(path).is_file():
            font = ImageFont.truetype(path, size)
            FONT_CACHE[cache_key] = font
            return font

    raise RuntimeError(
        "No supported font found. Install Arial, DejaVu Sans, or Liberation Sans."
    )


def fit_lines(draw, text, font, max_width, max_lines=2):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if draw.textbbox((0, 0), candidate, font=font)[2] <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) > max_lines:
        raise ValueError(f"Headline exceeds its layout: {text}")
    return lines


def draw_metric(draw, x, value, label, color, width=306):
    draw.rounded_rectangle((x, 443, x + width, 552), radius=9, fill=WHITE)
    draw.rounded_rectangle((x, 443, x + 5, 552), radius=2, fill=color)
    draw.text((x + 18, 455), value, font=load_font("bold", 38), fill=color)
    draw.text((x + 19, 506), label, font=load_font("bold", 12), fill=MUTED)


def draw_story(draw, story, index, x, y, width, height):
    region, headline, source, accent = story
    draw.rounded_rectangle(
        (x, y, x + width, y + height), radius=6, fill=WHITE
    )
    draw.rounded_rectangle((x, y, x + 4, y + height), radius=2, fill=accent)
    draw.text(
        (x + 13, y + 8),
        f"{index:02d}  {region}",
        font=load_font("bold", 11),
        fill=INK,
    )
    source_font = load_font("bold", 9)
    source_box = draw.textbbox((0, 0), source, font=source_font)
    source_width = source_box[2] + 12
    draw.rounded_rectangle(
        (x + width - source_width - 10, y + 6, x + width - 10, y + 22),
        radius=5,
        fill=accent,
    )
    draw.text(
        (x + width - source_width - 4, y + 8),
        source,
        font=source_font,
        fill=WHITE,
    )

    headline_font = load_font("bold", 15)
    lines = fit_lines(draw, headline, headline_font, width - 26)
    draw.multiline_text(
        (x + 13, y + 27),
        "\n".join(lines),
        font=headline_font,
        fill=INK,
        spacing=1,
    )


def render():
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)

    draw.rectangle((0, 0, WIDTH, 8), fill=RED)
    draw.text(
        (28, 22),
        "WORLD / FRIDAY, 04 DECEMBER 2026",
        font=load_font("bold", 12),
        fill=MUTED,
    )
    draw.text((26, 48), "THE WORLD", font=load_font("bold", 54), fill=INK)
    draw.text((28, 107), "IN FOCUS", font=load_font("bold", 30), fill=RED)
    draw.text(
        (246, 119),
        "A DAY OF SHOCKS, SHIFTS AND HARD NUMBERS",
        font=load_font("bold", 12),
        fill=MUTED,
    )
    draw.rounded_rectangle((780, 34, 996, 112), radius=10, fill=INK)
    draw.text((800, 49), "DAILY BRIEF", font=load_font("bold", 12), fill="#F3C77C")
    draw.text((800, 70), "5 NEWSROOMS", font=load_font("bold", 18), fill=WHITE)
    draw.text((800, 94), "16 STORIES / 5 SOURCES", font=load_font("regular", 10), fill="#E4E7E8")

    draw.rounded_rectangle((28, 158, 996, 423), radius=14, fill=INK)
    draw.rounded_rectangle((52, 181, 185, 204), radius=11, fill=RED)
    draw.text((65, 185), "LEAD STORY  /  RUSSIA", font=load_font("bold", 10), fill=WHITE)
    draw.text((49, 216), "05", font=load_font("bold", 108), fill="#F3C77C")
    draw.text((63, 326), "KILLED", font=load_font("bold", 17), fill=WHITE)
    draw.line((224, 184, 224, 396), fill="#465363", width=1)
    draw.text(
        (254, 184),
        "SAROV BLAST AT NON-NUCLEAR SITE",
        font=load_font("bold", 28),
        fill=WHITE,
    )
    draw.multiline_text(
        (254, 230),
        "An explosion at a Russian research complex killed five.\n"
        "Officials said the blast was at a conventional-munitions\n"
        "site; radiation levels were reported within normal limits.",
        font=load_font("regular", 17),
        fill="#E4E7E8",
        spacing=8,
    )
    draw.rounded_rectangle((254, 346, 969, 395), radius=7, fill="#22364D")
    draw.text(
        (270, 358),
        "BBC + NYT  /  OFFICIALS' ACCOUNT  /  DETAILS REMAIN LIMITED",
        font=load_font("bold", 12),
        fill="#F3C77C",
    )

    draw_metric(draw, 28, "-6,000", "02 / US JOBS IN NOVEMBER / CNN*", BLUE)
    draw_metric(draw, 359, "21", "03 / NEW TUAM REMAINS / BBC", GOLD)
    draw_metric(draw, 690, "5,000+", "04 / NEPAL FLOOD TOLL / NYT", RED)

    draw.text((29, 576), "BEYOND THE LEAD", font=load_font("bold", 15), fill=INK)
    draw.text(
        (795, 578),
        "12 MORE STORIES  /  SOURCES 05-16",
        font=load_font("bold", 10),
        fill=MUTED,
    )
    draw.line((28, 600, 996, 600), fill=INK, width=2)

    left = 28
    gap = 14
    card_width = 475
    card_height = 55
    row_gap = 5
    top = 612
    for offset, story in enumerate(STORIES):
        column = offset % 2
        row = offset // 2
        draw_story(
            draw,
            story,
            offset + 5,
            left + column * (card_width + gap),
            top + row * (card_height + row_gap),
            card_width,
            card_height,
        )

    footer_y = top + 6 * (card_height + row_gap) + 1
    draw.line((28, footer_y, 996, footer_y), fill=INK, width=2)
    draw.text(
        (29, footer_y + 9),
        "SOURCES + STORY NOTES: README  /  HEADLINES PARAPHRASED  /  ALL DATES 04 DEC",
        font=load_font("bold", 10),
        fill=INK,
    )
    draw.text(
        (29, footer_y + 25),
        "* CNN headline shown on its official homepage; article page unavailable at time of checking.",
        font=load_font("regular", 9),
        fill=MUTED,
    )

    return image


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    render().save(output_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
