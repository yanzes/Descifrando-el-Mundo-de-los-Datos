import os
from PIL import Image, ImageDraw, ImageFont

BASE = "D:/Proyectos/Descifrando-el-Mundo-de-los-Datos"
OUT = f"{BASE}/libro/assets/cubierta-tapa-blanda.jpg"

# KDP wrap cover: 6x9 in interior, 159 pages, white paper -> spine 0.358 in, bleed 0.125 in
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

# Spine x boundaries
spine_left = int(round((PAGE_W + BLEED) * DPI))
spine_right = int(round((PAGE_W + BLEED + SPINE) * DPI))
front_left = spine_right
back_right = spine_left

img = Image.new("RGB", (W, H), "#14429c")
draw = ImageDraw.Draw(img)

# Fonts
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

# Front cover: place portada image
portada = Image.open(f"{BASE}/libro/assets/portada.png").convert("RGB")
front_w = int(round(PAGE_W * DPI))
front_h = int(round(PAGE_H * DPI))
portada = portada.resize((front_w, front_h), Image.LANCZOS)
img.paste(portada, (front_left + int(round(BLEED*DPI)), int(round(BLEED*DPI))))

# Back cover text
back_text = """Analizar datos no es un privilegio de genios: es una forma de pensar con sentido común.

Durante más de diez años trabajando entre datos, preguntas difíciles y decisiones reales, aprendí que la diferencia entre el caos y la claridad no está en la fórmula más compleja, sino en saber mirar. Este libro nace para devolverle a la sociedad parte de ese camino: una guía práctica, visual y cercana para quienes están dando sus primeros pasos en el mundo de los datos.

A lo largo de 18 capítulos progresivos, aprenderás a limpiar, transformar, consultar y comunicar información con herramientas como Python, Pandas, SQL, Seaborn, Plotly y Jupyter Notebooks, respaldado por ejercicios resueltos, un proyecto final guiado y un repositorio listo para ejecutar.

Pero este libro también es una promesa personal: un legado para mis hijos y una prueba de que los sueños se cumplen cuando se combinan constancia, mejora continua y ganas de ayudar a otros.

Formato: 18 capítulos en 5 partes · Anexos A–E (glosario, herramientas, recursos, solucionario y proyecto final)
Stack práctico: Python, Pandas, SQL, Seaborn, Plotly y Jupyter Notebooks
Recursos: github.com/yanzes/Descifrando-el-Mundo-de-los-Datos

Autor / Edición: YANCO · 2026"""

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
titulo_back = "Descifrando el Mundo de los Datos"
subtitulo_back = "Guía práctica y visual para analizar datos con sentido común"

def draw_block(text, font, color, x, y, line_h):
    for ln in wrap_text(text, font, max_w, draw):
        draw.text((x, y), ln, font=font, fill=color)
        y += line_h
    return y

y = text_y
y = draw_block(titulo_back, title_font, "white", text_x, y, int(title_font.size * 1.15))
# Doble espaciado entre el título y el subtítulo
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

# Spine text (rotated)
spine_img = Image.new("RGB", (spine_right - spine_left, H), "#14429c")
sd = ImageDraw.Draw(spine_img)
# Title rotated
title_spine = "Descifrando el Mundo de los Datos"
author_spine = "YANCO"
# Draw on a temp image then rotate
tmp = Image.new("RGB", (H, spine_right - spine_left), "#14429c")
td = ImageDraw.Draw(tmp)
td.text((H//2 - 200, (spine_right-spine_left)//2 - 40), title_spine, font=author_font, fill="white", anchor="mm")
# simpler: draw vertical text using rotated
# We'll just draw text horizontally on spine_img rotated via paste
# Use Image.rotate approach:
spine_text_img = Image.new("RGBA", (spine_right-spine_left, H), (0,0,0,0))
std = ImageDraw.Draw(spine_text_img)
# draw title centered vertically along spine
cx = (spine_right - spine_left) // 2
# rotate text 90 deg: draw on horizontal then rotate
ht = Image.new("RGBA", (H, spine_right-spine_left), (0,0,0,0))
hd = ImageDraw.Draw(ht)
hd.text((H//2, (spine_right-spine_left)//2), title_spine, font=font("C:/Windows/Fonts/segoeuib.ttf", 40), fill="white", anchor="mm")
ht_rot = ht.rotate(90, expand=True)
spine_img.paste(ht_rot, (0,0), ht_rot)

# author
ha = Image.new("RGBA", (H, spine_right-spine_left), (0,0,0,0))
had = ImageDraw.Draw(ha)
had.text((H//2, (spine_right-spine_left)//2 + 260), author_spine, font=font("C:/Windows/Fonts/segoeuib.ttf", 34), fill="#a9852f", anchor="mm")
ha_rot = ha.rotate(90, expand=True)
spine_img.paste(ha_rot, (0,0), ha_rot)

img.paste(spine_img, (spine_left, 0))


img.save(OUT, "JPEG", quality=95, dpi=(DPI, DPI))
print("saved", OUT)
print("size", img.size)
