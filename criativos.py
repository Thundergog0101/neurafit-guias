# Terceiro criativo de cada produto (visual diferente: paginas reais do guia)
import pymupdf, pathlib
from PIL import Image, ImageDraw, ImageFont
UP = pathlib.Path("C:/Users/Pedro/NeuraStudio/.playwright-mcp/up")
F = lambda n, s: ImageFont.truetype(f"C:/Windows/Fonts/{n}", s)
def faz(saida, pdf, pags, fundo, cor, linhas, sub, rodape):
    W, H = 1080, 1350
    c = Image.new("RGB", (W, H), fundo); d = ImageDraw.Draw(c)
    d.text((W/2, 70), "NEURAFIT", font=F("arialbd.ttf", 34), fill=cor, anchor="mm")
    for i, t in enumerate(linhas): d.text((W/2, 170 + i*96), t, font=F("georgiab.ttf", 74), fill=cor, anchor="mm")
    d.text((W/2, 370), sub, font=F("arial.ttf", 36), fill="#33302c", anchor="mm")
    doc = pymupdf.open(UP / pdf)
    for pg, x, ang in ((pags[0], 90, 6), (pags[1], 500, -5)):
        px = doc[pg-1].get_pixmap(dpi=100)
        im = Image.frombytes("RGB", (px.width, px.height), px.samples).resize((490, 693)).convert("RGBA").rotate(ang, expand=True, resample=Image.BICUBIC)
        c.paste(im, (x, 440), im)
    d.rounded_rectangle((140, 1190, 940, 1290), 50, fill=cor)
    d.text((W/2, 1240), rodape, font=F("arialbd.ttf", 40), fill="white", anchor="mm")
    c.save(UP / saida, quality=92)
faz("natal_c.jpg", "NeuraFit_Natal_Fit_25_Receitas.pdf", (4, 11), "#F6EDDC", "#8E1522", ["O que vai na sua", "mesa de Natal?"], "25 receitas com ingredientes e preparo", "Guia em PDF • R$ 9,90")
faz("pilates_c.jpg", "NeuraFit_Pilates_em_Casa_21_Dias.pdf", (5, 9), "#F8E9E5", "#8A3F43", ["Veja o guia", "por dentro"], "Movimentos ilustrados e calendário de 21 dias", "Guia em PDF • R$ 9,90")
