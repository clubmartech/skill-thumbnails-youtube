#!/usr/bin/env python3
"""Confere thumbnails de YouTube e gera folha de prévia no tamanho do feed.

Uso:
    python3 conferir_thumb.py capa.jpg [outra.jpg ...] [--saida pasta] [--max-mb 2]

Bloqueia (código de saída 1): proporção fora de 16:9, menor que 1280x720,
formato diferente de JPG/PNG, arquivo acima de --max-mb.
Avisa: fundo acinzentado nas bordas, conteúdo encostado na margem, zona do
carimbo de duração (canto inferior direito) com muito detalhe.
Gera <saida>/folha-thumbs.jpg com cada capa em 360, 246 e 168 px de largura
e a zona do carimbo marcada em vermelho. O script mede; o olho decide.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageStat

LARGURAS = (360, 246, 168)
ZONA_CARIMBO = (0.80, 0.84, 1.0, 1.0)  # x0, y0, x1, y1 em fração da imagem


def zona(img, frac):
    w, h = img.size
    return img.crop((int(frac[0] * w), int(frac[1] * h), int(frac[2] * w), int(frac[3] * h)))


def conferir(caminho, max_mb):
    bloqueios, avisos = [], []
    tamanho_mb = os.path.getsize(caminho) / (1024 * 1024)
    with Image.open(caminho) as bruta:
        formato = bruta.format
        img = bruta.convert("RGB")
    w, h = img.size

    if formato not in ("JPEG", "PNG"):
        bloqueios.append(f"formato {formato}; use JPG ou PNG")
    if abs(w / h - 16 / 9) > 0.01:
        bloqueios.append(f"proporção {w}x{h} não é 16:9")
    if w < 1280 or h < 720:
        bloqueios.append(f"{w}x{h} abaixo de 1280x720")
    if tamanho_mb > max_mb:
        bloqueios.append(f"{tamanho_mb:.2f} MB acima de {max_mb} MB")

    # Fundo acinzentado: bordas com saturação baixa e luminância média (nem preto nem branco).
    borda = max(4, w // 40)
    faixas = [img.crop((0, 0, w, borda)), img.crop((0, h - borda, w, h)),
              img.crop((0, 0, borda, h)), img.crop((w - borda, 0, w, h))]
    cinzas = 0
    for f in faixas:
        hsv = ImageStat.Stat(f.convert("HSV"))
        sat, lum = hsv.mean[1], hsv.mean[2]
        if sat < 25 and 45 < lum < 210:
            cinzas += 1
    if cinzas >= 3:
        avisos.append("bordas acinzentadas: a marca usa fundo preto ou branco puros")

    # Conteúdo encostado: bordas com muita borda detectada (texto ou objeto cortado).
    bordas_img = img.convert("L").filter(ImageFilter.FIND_EDGES)
    for nome, f in zip(("topo", "base", "esquerda", "direita"),
                       [bordas_img.crop((0, 0, w, borda)), bordas_img.crop((0, h - borda, w, h)),
                        bordas_img.crop((0, 0, borda, h)), bordas_img.crop((w - borda, 0, w, h))]):
        if ImageStat.Stat(f).mean[0] > 28:
            avisos.append(f"detalhe forte na margem {nome}: confira se há texto ou objeto cortado")

    # Zona do carimbo de duração.
    if ImageStat.Stat(zona(bordas_img, ZONA_CARIMBO)).mean[0] > 22:
        avisos.append("detalhe forte no canto inferior direito: o carimbo de duração cobre essa área")

    return img, {"arquivo": caminho, "dimensoes": f"{w}x{h}", "mb": round(tamanho_mb, 2),
                 "bloqueios": bloqueios, "avisos": avisos}


def folha(imagens, destino):
    margem, rotulo = 16, 22
    alturas = [int(l * 9 / 16) for l in LARGURAS]
    largura_total = margem + sum(l + margem for l in LARGURAS)
    altura_linha = max(alturas) + rotulo + margem
    sheet = Image.new("RGB", (largura_total, margem + altura_linha * len(imagens)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (nome, img) in enumerate(imagens):
        y = margem + i * altura_linha
        d.text((margem, y), os.path.basename(nome), fill="black")
        x = margem
        for l, a in zip(LARGURAS, alturas):
            mini = img.resize((l, a), Image.LANCZOS)
            md = ImageDraw.Draw(mini)
            md.rectangle((int(ZONA_CARIMBO[0] * l), int(ZONA_CARIMBO[1] * a), l - 1, a - 1),
                         outline=(255, 64, 64), width=1)
            sheet.paste(mini, (x, y + rotulo))
            d.text((x, y + rotulo + a + 2), f"{l}px", fill=(90, 90, 90))
            x += l + margem
    sheet.save(destino, quality=92)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("imagens", nargs="+")
    p.add_argument("--saida", default=".")
    p.add_argument("--max-mb", type=float, default=2.0)
    a = p.parse_args()

    os.makedirs(a.saida, exist_ok=True)
    algum_bloqueio, carregadas = False, []
    for caminho in a.imagens:
        img, r = conferir(caminho, a.max_mb)
        carregadas.append((caminho, img))
        status = "BLOQUEIA" if r["bloqueios"] else ("AVISO" if r["avisos"] else "OK")
        algum_bloqueio |= bool(r["bloqueios"])
        print(f"{status:8} {r['arquivo']} · {r['dimensoes']} · {r['mb']} MB")
        for b in r["bloqueios"]:
            print(f"   ✗ {b}")
        for av in r["avisos"]:
            print(f"   ! {av}")
    destino = os.path.join(a.saida, "folha-thumbs.jpg")
    folha(carregadas, destino)
    print(f"folha de prévia: {destino} (abra e olhe cada capa nas três larguras)")
    sys.exit(1 if algum_bloqueio else 0)


if __name__ == "__main__":
    main()
