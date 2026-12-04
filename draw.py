#!/usr/bin/env python3
"""Draw a newspaper front page summarising the world news of 4 December 2026."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

BLACK = (15, 15, 15)
GREY = (90, 90, 90)
RULE = (40, 40, 40)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def headline(text, f, x, y, max_w, spacing=4):
    for line in wrap(text, f, max_w):
        d.text((x, y), line, font=f, fill=BLACK)
        y += f.size + spacing
    return y

def body(text, f, x, y, max_w, spacing=3):
    for line in wrap(text, f, max_w):
        d.text((x, y), line, font=f, fill=(45, 45, 45))
        y += f.size + spacing
    return y

def rule(x0, y, x1, width=2):
    d.line([(x0, y), (x1, y)], fill=RULE, width=width)

M = 44  # margin
# ---- Masthead ----
d.text((M, 26), "THE WORLD TODAY", font=SERIF_B(64), fill=BLACK)
d.text((M, 108), "Friday 4 December 2026", font=SANS_B(24), fill=BLACK)
d.text((W - M - d.textlength("Price: One Story", font=SANS(20)), 112),
       "Price: One Story", font=SANS(20), fill=GREY)
rule(M, 148, W - M, 4)
rule(M, 156, W - M, 1)

# ---- Lead story ----
y = 176
y = headline("Russia strikes Kyiv shopping mall", SERIF_B(46), M, y, W - 2 * M)
y = headline("in third straight day of attacks", SERIF_B(46), M, y, W - 2 * M)
y += 6
y = body("Russian missiles and drones hit a shopping mall in Kyiv on Friday, "
         "killing four people in the capital as Moscow pressed a third straight "
         "day of aerial attacks across Ukraine.", SANS(21), M, y, W - 2 * M)
y += 8
rule(M, y, W - M, 2)
y += 14

# ---- Two-column stories ----
col_w = (W - 2 * M - 28) // 2
left_x, right_x = M, M + col_w + 28

stories_left = [
    ("India passes women's reservation bill",
     "The Rajya Sabha passed the Delimitation and Women's Reservation Bills "
     "by 177 votes to 65, clearing a landmark reform."),
    ("Nvidia chief warns Senate on chip smuggling",
     "Jensen Huang told US senators that AI chips were smuggled and diverted "
     "to China, urging tighter export controls."),
    ("Hasina postpones return to Bangladesh",
     "The former prime minister delayed her planned return; an aide said her "
     "execution would be broadcast live."),
    ("Walmart names Bhagat as Flipkart CEO",
     "Rohit Bhagat takes over as Flipkart chief executive from February 2027."),
]
stories_right = [
    ("Anthropic to open AI lab in India",
     "The AI company plans an applied research lab in India as it expands "
     "its presence in the country."),
    ("Gukesh draws Game 7 at World Chess",
     "Defending champion D Gukesh drew Game 7 against Javokhir Sindarov at "
     "the 2026 World Chess Championship."),
    ("Ex-Assad aide held in France",
     "A former aide to Bashar al-Assad was detained in France over an alleged "
     "role in the 2013 Ghouta chemical attack."),
    ("Nobel chief denied second term",
     "Jorgen Watne Frydnes, head of the Nobel Peace Prize committee, was "
     "denied a second term."),
]

def column(stories, x, y0):
    y = y0
    for title, summary in stories:
        y = headline(title, SANS_B(22), x, y, col_w)
        y += 2
        y = body(summary, SANS(17), x, y, col_w)
        y += 10
        rule(x, y, x + col_w, 1)
        y += 12
    return y

def in_brief(items, x, y0):
    y = y0
    d.text((x, y), "IN BRIEF", font=SANS_B(20), fill=BLACK)
    y += 30
    rule(x, y, x + col_w, 1)
    y += 10
    for item in items:
        y = body("\u2022  " + item, SANS(17), x, y, col_w)
        y += 8
    return y

y_left = column(stories_left, left_x, y)
y_right = column(stories_right, right_x, y)
y_right = in_brief([
    "UAE withdraws from the Quad group on Sudan.",
    "UN seeks $2.8 billion to tackle hunger in the Horn of Africa.",
    "Magnitude 5.5 quake in Turkey's Corum province; magnitude 4.0 quake off "
    "Manhattan Beach, Los Angeles.",
], right_x, y_right + 4)
y = max(y_left, y_right)

# ---- Footer ----
rule(M, y, W - M, 2)
y += 12
rule(M, y, W - M, 1)
d.text((M, y + 8), "THE WORLD TODAY  -  Friday 4 December 2026  -  All the news that fits on one page.",
       font=SANS(15), fill=GREY)

img.save("/home/hatch/workspace/makefun-news-image-04/entry/entry.png")
print("saved entry.png", img.size)
