# Источник данных вкладки «Кровать: мастер»: python3 tools/mbed/mbed.py js -> строки var MBASES=…; var MBEDS=… для index.html.
# Всё с vente-unique.es, фото прямо с CDN магазина. Бриф Alex: матрас 180 × 200, подъёмный механизм, наружная ширина строго не больше 190 см.
# Готовые кровати 180 × 200 с мягким изголовьем на сайте все шире (букле: LIRIMO 195, FIDOZIA 195, MAZIRI 196, DILUDO 199, VANARI 200,
# FORIOSY 201,5 см, остальные 210–246). Поэтому кровать = основание с газлифтом 179–188 см + отдельное изголовье 180–190 см.
# Карточка = одно изголовье, основание выбирается переключателем на карточке (выбор общий для всех карточек, хранится в браузере).
# Изголовья: 8 в букле и 12 в других тканях (Alex, 14.12). Не подошли по ширине: VORIOTA 195, FORIOSY 201, PANIOTI 195, MASSIMO 193 см.
import json, sys
V = "https://www.vente-unique.es/p/"
C = "https://cdn1.vente-unique.com/thumbnails/product/"

# Основания 180 × 200 с газлифтом, не шире 190 см
BASES = [
 dict(k="FI", n="FIRMEO", w=1880, l=2110, price=229.99, url=V+"firmeo-somier-con-arcon-180-x-200-cm-en-tela-texturizada-beige-firmeo-de-ysmee", img=C+"4582/4582715/large/0/67983723.webp",
      mat="бежевая фактурная ткань, 188 × 211 см, газлифт, короб 180 × 200 × 27 см"),
 dict(k="HE", n="HESTIA", w=1800, l=2000, price=519.99, url=V+"hestia-canape-abatible-180-x-200-cm-crema-de-ysmee-hestia", img=C+"5058/5058521/large/0/68573682.webp",
      mat="кремовое, ровно 180 × 200 см, газлифт, два короба 85 × 185 × 25 см (поднимаются по половинам), сделано в Европе"),
 dict(k="SA", n="SALITA", w=1790, l=2010, price=379.99, url=V+"salita-somier-con-arcon-180-x-200-cm-con-almacenamiento-color-natural-claro-salita-de-ysmee", img=C+"5005/5005641/large/0/68415361.webp",
      mat="под светлое дерево, 179 × 201 см, газлифт, короб 967 л и открытые полки в изножье, сделано в Европе"),
 dict(k="TA", n="TALISO", w=1800, l=2010, price=399.99, url=V+"taliso-canape-abatible-180-x-200-cm-con-madera-maciza-color-natural-claro-taliso-de-ysmee", img=C+"5029/5029104/large/0/68829908.webp",
      mat="рама из массива липы, светлое дерево, 180 × 201 см, газлифт, короб 1132 л, сделано в Европе"),
]
BOU, FAB = "Букле", "Ткань"
# (id, название, slug, цена, ширина мм, высота мм, ткань, описание, фото). Все ставятся на пол между основанием и стеной
HB = [
 ("fr","FRANCESCO, белое букле, капитоне","francesco-cabecero-capitone-180-cm-tela-boucle-blanco-francesco",169.99,1845,1250,BOU,"Букле, белое, стёжка капитоне","4181/4181663/large/0/65537430.webp"),
 ("tp","Светло-бежевое букле, гладкое","cabecero-tapizado-de-180-cm-tejido-rizado-beige-claro",289.99,1800,1200,BOU,"Букле, светло-бежевое, гладкая панель, приходит собранным","2920/2920253/large/0/70631376.webp"),
 ("ln","Светло-бежевое букле, вертикальные швы","cabecero-180-cm-lines-tejido-rizado-beige-claro",369.00,1800,1200,BOU,"Букле, светло-бежевое, вертикальные швы, приходит собранным","2920/2920443/large/0/70631476.webp"),
 ("cp","Светло-бежевое букле, капитоне","cabecero-acolchado-de-180-cm-tejido-rizado-beige-claro",369.00,1800,1200,BOU,"Букле, светло-бежевое, стёжка капитоне, приходит собранным","2920/2920159/large/0/70581979.webp"),
 ("ttp","Терракотовое букле, гладкое","cabecero-tapizado-180-cm-tejido-rizado-terracota",289.99,1800,1200,BOU,"Букле, терракота, гладкая панель","2920/2920379/large/0/70631267.webp"),
 ("tln","Терракотовое букле, вертикальные швы","cabecero-180-cm-lines-tejido-rizado-terracota",369.00,1800,1200,BOU,"Букле, терракота, вертикальные швы","2920/2920366/large/0/70598129.webp"),
 ("tcp","Терракотовое букле, капитоне","cabecero-acolchado-de-180-cm-tejido-rizado-terracota",369.00,1800,1200,BOU,"Букле, терракота, стёжка капитоне","2920/2920166/large/0/70598268.webp"),
 ("gcp","Серое букле, капитоне","cabecero-acolchado-de-180-cm-tejido-rizado-gris",369.00,1800,1200,BOU,"Букле, серое, стёжка капитоне","2920/2920329/large/0/70581784.webp"),
 ("ffb","FRANCESCO, бежевая ткань, капитоне","francesco-cabecero-capitone-180-cm-tela-beige-francesco",169.99,1845,1250,FAB,"Ткань, бежевая, стёжка капитоне","2775/2775173/large/0/65537434.webp"),
 ("ffg","FRANCESCO, светло-серая ткань, капитоне","francesco-cabecero-capitone-180-cm-tela-gris-claro-francesco",169.99,1845,1250,FAB,"Ткань, светло-серая, стёжка капитоне","2775/2775177/large/0/65537426.webp"),
 ("ffo","FRANCESCO, оливковая ткань, капитоне","francesco-cabecero-capitone-180-cm-tela-verde-oliva-francesco",129.99,1845,1250,FAB,"Ткань, оливковая, стёжка капитоне","4170/4170975/large/0/59470611.webp"),
 ("riv","RIVADIO, бежевая ткань, вертикальные швы","rivadio-cabecero-con-costura-vertical-180-cm-tela-beige-rivadio",139.99,1900,1100,FAB,"Ткань (полиэстер с нейлоном), бежевая, вертикальные швы. Ровно 190 см","4839/4839385/large/0/67126513.webp"),
 ("tah","TAHIME, хлопок с льном, съёмный чехол","tahime-cabecero-desenfundable-190-cm-algodon-y-lino-beige-tahime",139.99,1900,1100,FAB,"80 % хлопок, 20 % лён, бежевый, чехол снимается. Ровно 190 см","4164/4164886/large/0/65536634.webp"),
 ("alv","ALVISE, ткань под лён, гвоздики по краю","alvise-cabecero-con-tachuelas-180-cm-tela-efecto-lino-beige-alvise",109.99,1900,1150,FAB,"Полиэстер под лён, бежевый, декоративные гвоздики. Ровно 190 см","4181/4181662/large/0/65536606.webp"),
 ("heb","HERMINE, бежевый бархат","hermine-cabecero-180-cm-terciopelo-beige-hermine",109.99,1800,1100,FAB,"Бархат, бежевый","4164/4164884/large/0/65537719.webp"),
 ("hev","HERMINE, зелёный бархат","hermine-cabecero-180-cm-terciopelo-verde-hermine",109.99,1800,1100,FAB,"Бархат, тёмно-зелёный","4164/4164882/large/0/65538047.webp"),
 ("pnt","Рогожка цвета жжёного беж, гладкое","cabecero-tapizado-180-cm-tela-natte-marron-beige",289.99,1800,1200,FAB,"Ткань-рогожка (панама), тёплый беж, гладкая панель, приходит собранным","2910/2910547/large/0/70598329.webp"),
 ("pnc","Светло-бежевая рогожка, капитоне","cabecero-acolchado-de-180-cm-tela-de-lona-natte-beige-claro",369.00,1800,1200,FAB,"Ткань-рогожка (панама), светло-бежевая, стёжка капитоне, приходит собранным","2920/2920171/large/0/70581792.webp"),
 ("vtc","Бархат цвета тауп, капитоне","cabecero-acolchado-de-180-cm-tela-de-terciopelo-color-topo",369.00,1800,1200,FAB,"Бархат, серо-коричневый, стёжка капитоне, приходит собранным","2920/2920257/large/0/70627018.webp"),
 ("fer","FERRARA, бежевая ткань Acualine","cabecero-tapizado-ferrara-acualine-190x120x8-cm-moonia",249.00,1900,1200,FAB,"Ткань Acualine (отталкивает воду и пятна), бежевая. Ровно 190 см (Moonia, продавец-партнёр площадки)","5195/5195026/large/0/68350653.webp"),
]
def cm(v): return f"{v/10:g}".replace(".", ",")
bases = [dict(b, W=b["w"], L=b["l"]) for b in BASES]
out = []
for id_, name, slug, price, W, H, kind, mat, img in HB:
    assert W <= 1900
    out.append({"id": "mbed:"+id_, "maker": "Изголовье · "+kind.lower()+" · Vente-unique", "name": name, "photo": C+img,
                "price": price, "old": None, "usd": False, "pfrom": False, "url": V+slug,
                "hw": W, "W": W, "H": H, "kind": kind, "bases": [b["k"] for b in BASES],
                "tags": [kind, "Подъёмный механизм", "Матрас 180 × 200"], "check": False,
                "mat": f"Изголовье: {mat}, {cm(W)} × {cm(H)} см, ставится на пол между основанием и стеной"})
assert len(out) == 20 and all(b["w"] <= 1900 for b in BASES)
if sys.argv[1:] == ["js"]:
    print("var MBASES=" + json.dumps({b["k"]: b for b in bases}, ensure_ascii=False) + ";")
    print("var MBEDS=" + json.dumps(out, ensure_ascii=False) + ";")
else:
    print(len(out), sum(x["kind"] == BOU for x in out))
