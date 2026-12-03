#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster (1024x1024) to entry.png.

Design, from what won the earlier editions of this contest: the judge reads at
thumbnail scale, so the date is the biggest thing on the page, the lead story
gets one dominant headline, and every other story is a visual tile (colour bar,
region chip, short headline) around a dotted world map -- never a text wall.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
INK = (18, 18, 20)
WHITE = (255, 255, 255)
RED = (192, 24, 44)
GREY = (84, 80, 74)
LIGHT_LINE = (205, 198, 182)

F_BLACK = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
F_DBOLD = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Bold.ttf"
F_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, size, max_w, min_size=11):
    """Largest size <= `size` at which `text` fits on one line of `max_w`."""
    while size > min_size and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 0.5
    return font(path, size)


def text_block(draw, xy, text, fnt, fill, max_w, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 118], fill=INK)
d.text((28, 14), "T H U R S D A Y   ·   T H E   W O R L D   I N   O N E   P I C T U R E",
       font=font(F_BOLD, 19), fill=(240, 120, 130))
d.text((26, 40), "3 DECEMBER 2026", font=font(F_BLACK, 66), fill=WHITE)
d.rectangle([760, 22, 996, 96], fill=RED)
d.text((778, 34), "20 STORIES", font=font(F_BLACK, 27), fill=WHITE)
d.text((778, 64), "5 CONTINENTS", font=font(F_BOLD, 19), fill=WHITE)
d.rectangle([0, 118, W, 124], fill=RED)

# ---------------------------------------------------------------- hero: Ukraine
HX, HY, HW, HH = 16, 136, 644, 256
d.rectangle([HX, HY, HX + HW, HY + HH], fill=(16, 28, 44))
# scene strip: skyline silhouette + burst, along the top of the panel
for bx, bw, bh in [(0, 52, 30), (60, 34, 44), (102, 58, 24), (168, 30, 50), (206, 64, 34),
                   (278, 36, 46), (322, 70, 26), (400, 34, 52), (442, 56, 30), (506, 40, 42)]:
    d.rectangle([HX + bx, HY + 62 - bh, HX + bx + bw, HY + 62], fill=(7, 13, 22))
import math
cx, cy = HX + HW - 84, HY + 44
for r, col in [(28, (255, 148, 48)), (18, (255, 190, 84)), (9, (255, 226, 150))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
for a in range(0, 360, 30):
    x2 = cx + 38 * math.cos(math.radians(a))
    y2 = cy + 38 * math.sin(math.radians(a))
    d.line([cx, cy, x2, y2], fill=(255, 148, 48), width=3)
d.text((HX + 22, HY + 74), "RUSSIA'S STRIKES KILL 25", font=font(F_BLACK, 43), fill=WHITE)
d.text((HX + 22, HY + 122), "ACROSS UKRAINE", font=font(F_BLACK, 43), fill=WHITE)
d.text((HX + 22, HY + 178),
       "Deadliest barrage since late November. A drone damages Germany's",
       font=font(F_REG, 19), fill=(205, 216, 228))
d.text((HX + 22, HY + 202),
       "embassy in Kyiv as NATO allies meet in Brussels.",
       font=font(F_REG, 19), fill=(205, 216, 228))
d.rectangle([HX + 22, HY + 232, HX + 150, HY + 234], fill=RED)

# ---------------------------------------------------------------- hero: Buffett
BX, BY, BW, BH = 676, 136, 332, 256
d.rectangle([BX, BY, BX + BW, BY + BH], fill=(238, 228, 203))
d.rectangle([BX, BY, BX + BW, BY + 8], fill=RED)
d.text((BX + 20, BY + 20), "OBITUARY", font=font(F_BOLD, 17), fill=RED)
d.text((BX + 16, BY + 40), "96", font=font(F_BLACK, 108), fill=INK)
d.text((BX + 20, BY + 158), "WARREN BUFFETT", font=font(F_BLACK, 31), fill=INK)
d.text((BX + 20, BY + 192), "DIES AT 96", font=font(F_BLACK, 31), fill=INK)
d.text((BX + 20, BY + 230), "The 'Oracle of Omaha', investing's icon.",
       font=font(F_REG, 15), fill=GREY)

# ---------------------------------------------------------------- world map strip
MX, MY, MW, MH = 16, 404, 992, 148
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(232, 238, 244))
d.text((MX + 16, MY + 8), "WHERE IT HAPPENED", font=font(F_BOLD, 16), fill=(31, 78, 121))

MAP_ROWS = [
    "        ##   #          #  #      ###  ####   #  #   ##                                        ",
    "     #########      #########   #############  ##################################   ##          ",
    "    ##########      ########   #####################################################  #        ",
    "     ########        ######     ##################################################              ",
    "      ######          ####       ################################################    #          ",
    "       ####           ##          ##############################################                  ",
    "        ##                         ##########################################       ##          ",
    "         #      #                   #################  ########################     ####        ",
    "                ##                   ################   ########################      ##        ",
    "                ###                   ##############     ######################                   ",
    "                 ###      #            ############       ####################        #         ",
    "                 ####    ###            #########          ##################       #####       ",
    "                  ###    #####           ########           ################      ########     ",
    "                  ####    ###             ######             ##############        ######      ",
    "                   ###     #               ####    ##         ############          ####       ",
    "                   ####                     ##    ####         ##########            ##        ",
    "                    ###                           #####         ########                       ",
    "                    ####                           ###           ######           ##           ",
    "                     ###                            #             #####          ######        ",
    "                     ##                                                ##           ########     ",
    "                     ##                                                                #####     ",
    "                      #                                                                 ##       ",
    "                      #                                                                             ",
    "                                                                                                    ",
]
COLS = max(len(r) for r in MAP_ROWS)
ROWS = len(MAP_ROWS)
cell_w = (MW - 24) / COLS
cell_h = (MH - 40) / ROWS
ox, oy = MX + 12, MY + 34
for ri, row in enumerate(MAP_ROWS):
    for ci, ch in enumerate(row):
        if ch == "#":
            x = ox + ci * cell_w
            y = oy + ri * cell_h
            d.ellipse([x, y, x + cell_w * 0.72, y + cell_h * 0.72], fill=(90, 130, 170))


def pin(lon, lat, n):
    x = ox + (lon + 180) / 360 * COLS * cell_w
    y = oy + (78 - lat) / 135 * ROWS * cell_h
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=RED, outline=WHITE, width=2)
    t = str(n)
    tw = d.textlength(t, font=font(F_BOLD, 11))
    d.text((x - tw / 2, y - 6), t, font=font(F_BOLD, 11), fill=WHITE)


# pins: 1 Kyiv, 2 Omaha, 3 Washington, 4 Beijing, 5 Riyadh, 6 Congo,
# 7 Mauritania, 8 Los Angeles, 9 Papua, 10 Lagos, 11 Delhi, 12 Brussels
for lon, lat, n in [(30, 50, 1), (-96, 41, 2), (-77, 39, 3), (116, 40, 4), (47, 25, 5),
                    (23, -2, 6), (-16, 20, 7), (-118, 34, 8), (141, -5, 9), (3, 7, 10),
                    (77, 29, 11), (4, 51, 12)]:
    pin(lon, lat, n)

# ---------------------------------------------------------------- story tiles
CAT = {
    "JUSTICE": (70, 84, 102), "POLITICS": (31, 78, 121), "TECH": (14, 124, 123),
    "HEALTH": (46, 125, 50), "CONFLICT": (179, 32, 44), "MIGRATION": (199, 91, 18),
    "DISASTER": (199, 91, 18), "CLIMATE": (47, 127, 196), "SCIENCE": (106, 74, 158),
    "SPORT": (161, 44, 107),
}
TILES = [
    ("US · JUSTICE", "JUSTICE", "SENATE VOTES TO RELEASE EPSTEIN FILES",
     "Unanimous vote forces out records"),
    ("ASIA · POLITICS", "POLITICS", "XI BACKS KIM IN BEIJING SUMMIT",
     "Kim's first state visit to Beijing"),
    ("US · TECH", "TECH", "NVIDIA CHIEF FACES CONGRESS",
     "Huang quizzed over chips to China"),
    ("AFRICA · HEALTH", "HEALTH", "EBOLA VACCINE TRIAL BEGINS IN CONGO",
     "Outbreak has killed over 6,000"),
    ("MIDEAST · CONFLICT", "CONFLICT", "MISSILE DEBRIS INJURES 4 IN RIYADH",
     "Intercepted over the Saudi capital"),
    ("AFRICA · MIGRATION", "MIGRATION", "100 FEARED DEAD OFF MAURITANIA",
     "Migrant boat sinks in the Atlantic"),
    ("US · DISASTER", "DISASTER", "RECORD STORM FLOODS CALIFORNIA",
     "Extreme rain, floods and mudslides"),
    ("WORLD · CLIMATE", "CLIMATE", "COP31 OPENS, SPLIT ON FOSSIL FUELS",
     "Climate talks begin amid deep divisions"),
    ("WORLD · SCIENCE", "SCIENCE", "GAIA CHARTS BILLIONS OF STARS",
     "New map of the Milky Way unveiled"),
    ("ASIA-PACIFIC", "CONFLICT", "UNREST KILLS 17 IN PAPUA",
     "Deadly clashes in Indonesia's east"),
    ("AFRICA · SPORT", "SPORT", "HAKIMI TOPS AFRICA'S AWARDS",
     "Chawinga wins the women's prize"),
    ("INDIA · POLITICS", "POLITICS", "INDIA DEBATES WOMEN'S SEAT QUOTA",
     "Parliament debates reservation bills"),
]
TX, TY, TW, TH, GAP = 16, 564, 239, 106, 12
for i, (chip, cat, head, sub) in enumerate(TILES):
    x = TX + (i % 4) * (TW + GAP)
    y = TY + (i // 4) * (TH + GAP)
    d.rectangle([x, y, x + TW, y + TH], fill=WHITE)
    d.rectangle([x, y, x + TW, y + 7], fill=CAT[cat])
    d.text((x + 10, y + 13), chip, font=font(F_BOLD, 12.5), fill=CAT[cat])
    text_block(d, (x + 10, y + 33), head, font(F_DBOLD, 20), INK, TW - 18, 23)
    d.text((x + 10, y + 82), sub, font=fit_font(d, sub, F_REG, 13.5, TW - 18), fill=GREY)

# ---------------------------------------------------------------- in brief
IY = 916
d.rectangle([16, IY, 92, IY + 26], fill=RED)
d.text((24, IY + 4), "IN BRIEF", font=font(F_BOLD, 15), fill=WHITE)
briefs = ("Pope condemns attacks on West Bank churches  ·  Ford recalls 704,000 vehicles  ·  "
          "AI-tool hackers stole 740,000 card records  ·  Pakistan collapse toll hits 16  ·  "
          "El Salvador mass trial: 500+ gang suspects  ·  Korea upholds ex-first lady's jail term")
brief_size = 16.5
while brief_size > 13 and len(wrap(d, briefs, font(F_REG, brief_size), 904)) > 2:
    brief_size -= 0.5
text_block(d, (104, IY - 2), briefs, font(F_REG, brief_size), INK, 904, 21)

# ---------------------------------------------------------------- markets ticker
KY = 966
d.rectangle([0, KY, W, H], fill=INK)
d.text((28, KY + 18), "MARKETS", font=font(F_BLACK, 22), fill=(240, 120, 130))
d.text((176, KY + 20),
       "US 10-YEAR YIELD 5.08%  ·  BRENT $95.50  ·  BITCOIN UNDER $60,000  ·  S&P 500 7,401",
       font=font(F_BOLD, 20), fill=WHITE)

img.save("/home/hatch/workspace/makefun/news-image-20261203-entry/entry.png")
print("saved")
