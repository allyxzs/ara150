
#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (PIL) refletindo a UI escura."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BG, CARD, LARANJA, CLARO, SUAVE = (13, 7, 4), (32, 19, 11), (255, 122, 26), (247, 236, 228), (216, 189, 169)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fonte(tam, bold=False):
    return ImageFont.truetype(FB if bold else FR, tam)


def figura(d, cx, cy, escala=1.0, braco=0):
    d.ellipse([cx - 130*escala, cy - 130*escala, cx + 130*escala, cy + 130*escala], outline=(90, 45, 15), width=3)
    d.ellipse([cx - 96*escala, cy - 96*escala, cx + 96*escala, cy + 96*escala], outline=(64, 32, 12), width=2)
    cab = (cx + 4*escala, cy - 88*escala)
    d.ellipse([cab[0]-20*escala, cab[1]-20*escala, cab[0]+20*escala, cab[1]+20*escala], fill=LARANJA)
    pescoco, quadril = (cx, cy - 62*escala), (cx - 6*escala, cy + 6*escala)
    mao1 = (cx - 62*escala, cy - 118*escala - braco*escala)
    mao2 = (cx + 66*escala, cy - 84*escala + braco*escala)
    for a, b in [(pescoco, quadril), (pescoco, mao1), (pescoco, mao2),
                 (quadril, (cx - 44*escala, cy + 108*escala)),
                 (quadril, (cx + 48*escala, cy + 100*escala))]:
        d.line([a, b], fill=(255, 179, 122), width=max(3, int(11*escala)))
    d.line([(cx - 84*escala, cy + 124*escala), (cx + 92*escala, cy + 124*escala)], fill=LARANJA, width=5)


def cena(segundos=40, fracao=0.55, braco=0):
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img, "RGBA")
    for r in range(420, 0, -30):
        d.ellipse([1280-r, -r//2, 1280+r, r], fill=(255, 122, 26, 7))
    d.text((48, 36), "ARA 150 · Corpo em Movimento", font=fonte(30, True), fill=CLARO)
    for i, pill in enumerate(["Rotina guiada", "Postura", "API"]):
        x = 760 + i * 168
        d.rounded_rectangle([x, 32, x + 152, 76], 22,
                            fill=LARANJA if i == 0 else (40, 26, 16))
        d.text((x + 18, 43), pill, font=fonte(17, i == 0), fill=(26, 13, 2) if i == 0 else CLARO)
    d.rounded_rectangle([48, 104, 1232, 164], 18, fill=(46, 24, 8), outline=(255, 122, 26, 120))
    d.text((72, 122), "Pare se doer. Conteúdo educacional para iniciantes.", font=fonte(20, True), fill=(255, 179, 122))
    d.rounded_rectangle([48, 188, 812, 752], 30, fill=CARD, outline=(255, 255, 255, 36))
    d.text((84, 220), "Mexa-se 12 minutos,", font=fonte(44, True), fill=CLARO)
    d.text((84, 272), "sem sair do lugar.", font=fonte(44, True), fill=(255, 140, 58))
    figura(d, 240, 520, 1.05, braco)
    d.text((430, 420), f"00:{segundos:02d}", font=fonte(96, True), fill=(255, 255, 255))
    d.rounded_rectangle([430, 540, 760, 586], 23, fill=(255, 122, 26, 40))
    d.text((452, 551), "3/14 · Rotação torácica · coluna", font=fonte(18), fill=(255, 179, 122))
    d.rounded_rectangle([430, 612, 620, 668], 28, fill=LARANJA)
    d.text((466, 626), "▶ Começar", font=fonte(21, True), fill=(26, 13, 2))
    d.arc([660, 600, 770, 710], -90, -90 + 360 * fracao, fill=LARANJA, width=11)
    d.rounded_rectangle([836, 188, 1232, 752], 30, fill=CARD, outline=(255, 255, 255, 36))
    d.text((872, 220), "Montar rotina", font=fonte(30, True), fill=CLARO)
    for i, (rot, val) in enumerate([("Objetivo", "Mobilidade"), ("Minutos", "12"),
                                    ("Nível", "Iniciante"), ("Semana", "1")]):
        y = 286 + i * 92
        d.text((872, y), rot, font=fonte(17), fill=SUAVE)
        d.rounded_rectangle([872, y + 26, 1196, y + 76], 14, fill=(28, 16, 8), outline=(255, 255, 255, 40))
        d.text((892, y + 38), val, font=fonte(20), fill=CLARO)
    d.rounded_rectangle([872, 664, 1072, 720], 28, fill=LARANJA)
    d.text((900, 678), "Montar rotina", font=fonte(19, True), fill=(26, 13, 2))
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena().save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(segundos=40 - i * 4, fracao=0.55 + i * 0.045, braco=round(14 * math.sin(i)))
               .resize((960, 600)) for i in range(10)]
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=420, loop=0)
    print("assets gerados: print.png, demo.gif")


if __name__ == "__main__":
    main()
