# Источник данных вкладки «Кровать: мастер-спальня»: python3 tools/mbed/mbed.py js -> строка var MBEDS=… для index.html.
# Всё с vente-unique.es, фото прямо с CDN магазина. Бриф: подъёмный механизм, изголовье в букле, желательно матрас 180 × 200,
# наружная ширина строго не больше 190 см.
# Готовые кровати 180 × 200 с букле на сайте все шире: LIRIMO 195, FIDOZIA 195, MAZIRI 196, DILUDO 199, VANARI 200, FORIOSY 201,5 см,
# остальные 210–246 см. Поэтому каждый вариант = основание с газлифтом 179–188 см (FIRMEO, HESTIA, SALITA, TALISO) + отдельное изголовье в букле 180–184,5 см.
# Кровати под 160 × 200 Alex убрал (14.12): только матрас 180 × 200.
import json, sys
V = "https://www.vente-unique.es/p/"
C = "https://cdn1.vente-unique.com/thumbnails/product/"
LIFT, BOU = "Подъёмный механизм", "Изголовье букле"
M180 = "180 × 200"

# Основания 180 × 200 с газлифтом, не шире 190 см: (название, slug, цена, ширина, длина, описание, фото)
BASES = {
 "FI": ("FIRMEO", "firmeo-somier-con-arcon-180-x-200-cm-en-tela-texturizada-beige-firmeo-de-ysmee", 229.99, 1880, 2110,
        "основание FIRMEO (YSMÉE): бежевая фактурная ткань, газлифт, короб 180 × 200 × 27 см, 188 × 211 см", "4582/4582715/large/0/67983723.webp"),
 "HE": ("HESTIA", "hestia-canape-abatible-180-x-200-cm-crema-de-ysmee-hestia", 519.99, 1800, 2000,
        "основание HESTIA (YSMÉE): кремовое, ровно 180 × 200 см, газлифт, два короба 85 × 185 × 25 см (поднимаются по половинам), сделано в Европе", "5058/5058521/large/0/68573682.webp"),
 "SA": ("SALITA", "salita-somier-con-arcon-180-x-200-cm-con-almacenamiento-color-natural-claro-salita-de-ysmee", 379.99, 1790, 2010,
        "основание SALITA (YSMÉE): под светлое дерево, 179 × 201 см, газлифт, короб 967 л и открытые полки в изножье, сделано в Европе", "5005/5005641/large/0/68415361.webp"),
 "TA": ("TALISO", "taliso-canape-abatible-180-x-200-cm-con-madera-maciza-color-natural-claro-taliso-de-ysmee", 399.99, 1800, 2010,
        "основание TALISO (YSMÉE): рама из массива липы, светлое дерево, 180 × 201 см, газлифт, короб 1132 л, сделано в Европе", "5029/5029104/large/0/68829908.webp"),
}
# Изголовья в букле не шире 190 см (на сайте других нет: VORIOTA 195, FORIOSY 201 см). Ставятся на пол между основанием и стеной
HB = {
 "fr": ("FRANCESCO, белое капитоне", "francesco-cabecero-capitone-180-cm-tela-boucle-blanco-francesco", 169.99, 1845, 1250, "4181/4181663/large/0/65537430.webp"),
 "tp": ("светло-бежевое, гладкое", "cabecero-tapizado-de-180-cm-tejido-rizado-beige-claro", 289.99, 1800, 1200, "2920/2920253/large/0/70631376.webp"),
 "ln": ("светло-бежевое, вертикальные швы", "cabecero-180-cm-lines-tejido-rizado-beige-claro", 369.00, 1800, 1200, "2920/2920443/large/0/70631476.webp"),
 "cp": ("светло-бежевое капитоне", "cabecero-acolchado-de-180-cm-tejido-rizado-beige-claro", 369.00, 1800, 1200, "2920/2920159/large/0/70581979.webp"),
 "ttp": ("терракотовое, гладкое", "cabecero-tapizado-180-cm-tejido-rizado-terracota", 289.99, 1800, 1200, "2920/2920379/large/0/70631267.webp"),
 "tln": ("терракотовое, вертикальные швы", "cabecero-180-cm-lines-tejido-rizado-terracota", 369.00, 1800, 1200, "2920/2920366/large/0/70598129.webp"),
 "tcp": ("терракотовое капитоне", "cabecero-acolchado-de-180-cm-tejido-rizado-terracota", 369.00, 1800, 1200, "2920/2920166/large/0/70598268.webp"),
 "gcp": ("серое капитоне", "cabecero-acolchado-de-180-cm-tejido-rizado-gris", 369.00, 1800, 1200, "2920/2920329/large/0/70581784.webp"),
}
# id не меняем: c1–c6 были в первой версии вкладки
COMBOS = [("c1","FI","fr"),("c5","HE","fr"),("c7","SA","fr"),("c8","TA","fr"),
          ("c2","FI","tp"),("c6","HE","tp"),("c9","SA","tp"),("c10","TA","tp"),
          ("c3","FI","ln"),("c11","HE","ln"),("c12","SA","ln"),("c13","TA","ln"),
          ("c4","FI","cp"),("c14","HE","cp"),("c15","SA","cp"),("c16","TA","cp"),
          ("c17","FI","ttp"),("c18","TA","tln"),("c19","SA","tcp"),("c20","HE","gcp")]

def cm(v): return f"{v/10:g}".replace(".", ",")
out = []
for id_, bk, hk in COMBOS:
    bn, bslug, bp, bw, bl, bmat, bimg = BASES[bk]
    hn, hslug, hp, hw, hh, himg = HB[hk]
    W = max(bw, hw)
    out.append({"id": "mbed:"+id_, "maker": "Матрас "+M180+" · основание + изголовье · Vente-unique", "name": bn+" + изголовье "+hn,
                "photo": C+himg, "price": round(bp+hp, 2), "old": None, "usd": False, "pfrom": False,
                "note": f"{bp:.2f} + {hp:.2f} €: основание + изголовье".replace(".", ","),
                "url": V+bslug, "links": [{"n": "Изголовье на сайте", "url": V+hslug}],
                "mood": [{"l": "Изголовье", "n": hn, "img": C+himg}, {"l": "Основание", "n": bn, "img": C+bimg}],
                "dims": f"{cm(W)} × {cm(bl)} × {cm(hh)} см, Ш × Д × В · матрас {M180}", "W": W, "L": bl, "H": hh,
                "tags": [LIFT, BOU], "check": False,
                "mat": f"Изголовье: букле, {cm(hw)} × {cm(hh)} см, ставится на пол между основанием и стеной. Под ним {bmat}"})
assert all(x["W"] <= 1900 for x in out) and len(out) == 20
if sys.argv[1:] == ["js"]:
    print("var MBEDS=" + json.dumps(out, ensure_ascii=False) + ";")
else:
    print(len(out), [x["W"] for x in out])
