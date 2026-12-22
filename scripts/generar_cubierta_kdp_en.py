"""
Generates the English KDP paperback wrap cover (back + spine + front).

KDP wrap cover: 6x9 in interior, 159 pages, white paper -> spine 0.358 in, bleed 0.125 in.
Output: libro/assets/cubierta-tapa-blanda-en.jpg
"""

from PIL import Image, ImageDraw, ImageFont

BASE = "D:/Proyectos/Descifrando-el-Mundo-de-los-Datos"
OUT = f"{BASE}/libro/assets/cubierta-tapa-blanda-en.jpg"

PAGE_W = 6.0
PAGE_H = 9.0
SPINE = 0.358
BLEED = 0.125
DPI = 300

total_w_in = PAGE_W + SPINE + PAGE_W + 2 * BLEED
total_h_in = PAGE_H + 2 * BLEED
W = int(round(total_w_in * DPI))
H = int(round(total_h_in * DPI))
print("cover size", W, H)

spine_left = int(round((PAGE_W + BLEED) * DPI))
spine_right = int(round((PAGE_W + BLEED + SPINE) * DPI))
front_left = spine_right
back_right = spine_left

img = Image.new("RGB", (W, H), "#14429c")
draw = ImageDraw.Draw(img)


def font(name, size):
    try:
        return ImageFont.truetype(name, size)
    except Exception:
        return ImageFont.load_default()


title_font = font("C:/Windows/Fonts/segoeuib.ttf", 96)
subtitle_font = font("C:/Windows/Fonts/segoeui.ttf", 48)
author_font = font("C:/Windows/Fonts/segoeuib.ttf", 60)
body_font = font("C:/Windows/Fonts/segoeui.ttf", 34)
small_font = font("C:/Windows/Fonts/segoeui.ttf", 26)

# Front cover
portada = Image.open(f"{BASE}/libro/assets/portada-en.png").convert("RGB")
front_w = int(round(PAGE_W * DPI))
front_h = int(round(PAGE_H * DPI))
portada = portada.resize((front_w, front_h), Image.LANCZOS)
img.paste(portada, (front_left + int(round(BLEED * DPI)), int(round(BLEED * DPI))))

# Back cover text
back_text = """Analyzing data is not a privilege of geniuses: it is a way of thinking with common sense.

For more than ten years working among data, difficult questions, and real decisions, I learned that the difference between chaos and clarity is not in the most complex formula, but in knowing how to look. This book was born to give back to society part of that path: a practical, visual, and close guide for those taking their first steps in the world of data.

Across 18 progressive chapters, you will learn to clean, transform, query, and communicate information with tools such as Python, Pandas, SQL, Seaborn, Plotly, and Jupyter Notebooks, supported by solved exercises, a guided capstone project, and a repository ready to run.

But this book is also a personal promise: a legacy for my children and proof that dreams come true when constancy, continuous improvement, and the desire to help others come together.

Format: 18 chapters in 5 parts · Appendices A–E (glossary, tools, resources, solutions, and capstone project)
Practical stack: Python, Pandas, SQL, Seaborn, Plotly, and Jupyter Notebooks
Resources: github.com/yanzes/Descifrando-el-Mundo-de-los-Datos

Author / Edition: YANCO · 2026"""

margin = int(round(0.5 * DPI))
text_x = int(round(BLEED * DPI)) + margin
text_y = int(round(BLEED * DPI)) + margin
max_w = back_right - text_x - margin


def wrap_text(text, font, max_width, draw):
    lines = []
    for para in text.split("\n"):
        if para.strip() == "":
            lines.append("")
            continue
        words = para.split()
        cur = ""
        for w in words:
            test = (cur + " " + w).strip()
            if draw.textlength(test, font=font) <= max_width:
                cur = test
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


# Back cover: title, double spacing to subtitle, subtitle, then body text
titulo_back = "Deciphering the World of Data"
subtitulo_back = "A practical, visual guide to analyzing with common sense"


def draw_block(text, font, color, x, y, line_h):
    for ln in wrap_text(text, font, max_w, draw):
        draw.text((x, y), ln, font=font, fill=color)
        y += line_h
    return y


y = text_y
y = draw_block(titulo_back, title_font, "white", text_x, y, int(title_font.size * 1.15))
# Double spacing between title and subtitle
y += int(subtitle_font.size * 2)
y = draw_block(subtitulo_back, subtitle_font, "#a9852f", text_x, y, int(subtitle_font.size * 1.25))
y += int(body_font.size * 0.9)

lines = wrap_text(back_text, body_font, max_w, draw)
for ln in lines:
    if ln == "":
        y += int(body_font.size * 0.6)
        continue
    draw.text((text_x, y), ln, font=body_font, fill="white")
    y += int(body_font.size * 1.35)

# Spine (rotated)
spine_img = Image.new("RGB", (spine_right - spine_left, H), "#14429c")
title_spine = "Deciphering the World of Data"
author_spine = "YANCO"

ht = Image.new("RGBA", (H, spine_right - spine_left), (0, 0, 0, 0))
hd = ImageDraw.Draw(ht)
hd.text(
    (H // 2, (spine_right - spine_left) // 2),
    title_spine,
    font=font("C:/Windows/Fonts/segoeuib.ttf", 40),
    fill="white",
    anchor="mm",
)
ht_rot = ht.rotate(90, expand=True)
spine_img.paste(ht_rot, (0, 0), ht_rot)

ha = Image.new("RGBA", (H, spine_right - spine_left), (0, 0, 0, 0))
had = ImageDraw.Draw(ha)
had.text(
    (H // 2, (spine_right - spine_left) // 2 + 260),
    author_spine,
    font=font("C:/Windows/Fonts/segoeuib.ttf", 34),
    fill="#a9852f",
    anchor="mm",
)
ha_rot = ha.rotate(90, expand=True)
spine_img.paste(ha_rot, (0, 0), ha_rot)

img.paste(spine_img, (spine_left, 0))

img.save(OUT, "JPEG", quality=95, dpi=(DPI, DPI))
print("saved", OUT)
print("size", img.size)
