# Источник данных вкладки «Кровать: мастер-спальня»: python3 tools/mbed/mbed.py js -> строка var MBEDS=… для index.html.
# Всё с vente-unique.es, фото прямо с CDN магазина. Бриф: подъёмный механизм, изголовье в букле, желательно матрас 180 × 200,
# наружная ширина строго не больше 190 см.
# Готовые кровати 180 × 200 с букле на сайте все шире: LIRIMO 195, FIDOZIA 195, MAZIRI 196, DILUDO 199, VANARI 200, FORIOSY 201,5 см,
# остальные 210–246 см. Поэтому 180 × 200 = основание с подъёмом (HESTIA ровно 180 см, FIRMEO 188 см) + отдельное изголовье в букле 180–184,5 см,
# а дальше готовые кровати под матрас 160 × 200 (167–189 см).
import json, sys
V = "https://www.vente-unique.es/p/"
C = "https://cdn1.vente-unique.com/thumbnails/product/"
LIFT, BOU = "Подъёмный механизм", "Изголовье букле"
M180, M160 = "180 × 200", "160 × 200"

# Основания 180 × 200 (без изголовья)
FIRMEO = ("FIRMEO", "firmeo-somier-con-arcon-180-x-200-cm-en-tela-texturizada-beige-firmeo-de-ysmee", 229.99, 1880, 2110,
          "основание FIRMEO (YSMÉE): бежевая фактурная ткань, газлифт, короб 180 × 200 × 27 см, 188 × 211 см")
HESTIA = ("HESTIA", "hestia-canape-abatible-180-x-200-cm-crema-de-ysmee-hestia", 519.99, 1800, 2000,
          "основание HESTIA (YSMÉE): кремовое, ровно 180 × 200 см, газлифт, два короба 85 × 185 × 25 см (поднимаются по половинам), сделано в Европе")
# Изголовья в букле, ставятся на пол между основанием и стеной
HB = {
 "fr": ("FRANCESCO, белое капитоне", "francesco-cabecero-capitone-180-cm-tela-boucle-blanco-francesco", 169.99, 1845, 1250, "4181/4181663/large/0/65537430.webp"),
 "tp": ("светло-бежевое, гладкое", "cabecero-tapizado-de-180-cm-tejido-rizado-beige-claro", 289.99, 1800, 1200, "2920/2920253/large/0/70631376.webp"),
 "ln": ("светло-бежевое, вертикальные швы", "cabecero-180-cm-lines-tejido-rizado-beige-claro", 369.00, 1800, 1200, "2920/2920443/large/0/70631476.webp"),
 "cp": ("светло-бежевое капитоне", "cabecero-acolchado-de-180-cm-tejido-rizado-beige-claro", 369.00, 1800, 1200, "2920/2920159/large/0/70581979.webp"),
}
COMBOS = [("c1", FIRMEO, "fr"), ("c2", FIRMEO, "tp"), ("c3", FIRMEO, "ln"), ("c4", FIRMEO, "cp"), ("c5", HESTIA, "fr"), ("c6", HESTIA, "tp")]

# Готовые кровати под 160 × 200: (id, название, slug, цена, ширина, длина, высота изголовья, теги, материалы, фото)
B160 = [
 ("b1","MAZIRI, белое букле","maziri-canape-abatible-160-x-200-cm-tela-de-rizo-blanco-maziri",329.99,1730,2180,970,[],"Букле, газлифт, изголовье 173 × 97 см","2046/2046829/large/0/65873073.webp"),
 ("b2","MAZIRI, терракотовое букле","maziri-canape-abatible-160-x-200-cm-tela-boucle-terracota-maziri",329.99,1730,2180,970,[],"Букле, газлифт, изголовье 173 × 97 см","3878/3878013/large/0/67983676.webp"),
 ("b3","LIRIMO, кремовое букле","lirimo-canape-abatible-de-160-x-200-cm-tela-de-felpa-crema-lirimo",279.99,1750,2140,1110,[],"Букле, газлифт, высокое изголовье 111 см","3481/3481979/large/0/71185297.webp"),
 ("b4","LIRIMO с подсветкой, кремовое букле","lirimo-canape-abatible-160-x-200-cm-tela-boucle-con-leds-crema-lirimo",269.99,1670,2090,1190,["Подсветка"],"Букле, газлифт, LED-подсветка в изголовье, короб 160 × 200 × 25 см. Самая узкая: 167 см","5028/5028906/large/0/68573399.webp"),
 ("b5","DILUDO, бежевое букле","diludo-canape-abatible-160-x-200-cm-tela-boucle-beige-diludo",369.99,1790,2210,1020,[],"Букле, газлифт, короб 162 × 202 см","4621/4621303/large/0/68302659.webp"),
 ("b6","FIDOZIA, бежевое букле","fidozia-canape-abatible-160-x-200-cm-tela-boucle-beige-fidozia",349.99,1750,2160,1070,[],"Букле, газлифт","4819/4819914/large/0/67213849.webp"),
 ("b7","FIDOZIA, букле серо-коричневое","fidozia-canape-abatible-160-x-200-cm-tela-boucle-topo-fidozia",349.99,1750,2160,1070,[],"Букле цвета тауп, газлифт","4819/4819918/large/0/67112386.webp"),
 ("b8","VANARI, белое букле","canape-abatible-160-x-200-cm-tela-rizada-blanco-vanari",429.99,1810,2250,950,[],"Букле, газлифт, ламели из берёзы, короб 162 × 202 см","1285/1285959/large/0/65910547.webp"),
 ("b9","FORIOSY, бежевое букле","foriosy-canape-abatible-160-x-200-cm-tela-boucle-beige-foriosy",419.99,1815,2210,1020,[],"Букле, газлифт, 24 ламели","4170/4170988/large/0/66027852.webp"),
 ("b10","Бежевое букле, стёганое изголовье","cama-matrimonial-160-200-cm-en-boucle-beige-con-elevacion-hidraulica-cabecero-acolchado-somier-de-laminas",419.99,1800,2230,990,[],"Букле, гидравлический подъём, ламели (продавец-партнёр площадки)","5185/5185965/large/0/68298878.webp"),
 ("b11","Бежевое букле, капитоне","cama-acolchada-hidraulica-160-200-cm-boucle-beige-cama-matrimonial-con-almacenamiento-y-somier-de-laminas",426.00,1890,2190,1000,[],"Букле, гидравлический подъём, ламели. Ровно в лимит: 189 см (продавец-партнёр площадки)","5186/5186169/large/0/68300699.webp"),
 ("b12","Белое букле, мягкое изголовье","cama-con-almacenamiento-de-160-x-200-cm-con-sistema-hidraulico-y-cabecero-acolchado-boucle-blanco-colchon-no-incluido",440.99,1750,2200,1040,[],"Букле, гидравлический подъём (продавец-партнёр площадки)","5233/5233363/large/0/68973305.webp"),
 ("b13","Белое букле, полукруглое изголовье","cama-de-almacenamiento-para-adultos-de-160-x-200-cm-con-cabecero-semicircular-tela-boucle-blanco",509.99,1750,2200,1040,[],"Букле, тихий гидравлический подъём, полукруглое изголовье (продавец-партнёр площадки)","5181/5181762/large/0/68254523.webp"),
 ("b14","Белое букле, мягкий короб","cama-doble-tapizada-con-arcon-160x200-cm-con-somier-de-laminas-tela-boucle-blanco-colchon-no-incluido",498.99,1750,2170,950,[],"Букле, гидравлический подъём, ламели (продавец-партнёр площадки)","4987/4987551/large/0/65658794.webp"),
]

def cm(v): return f"{v/10:g}".replace(".", ",")
out = []
for id_, base, hk in COMBOS:
    bn, bslug, bp, bw, bl, bmat = base
    hn, hslug, hp, hw, hh, himg = HB[hk]
    W = max(bw, hw)
    out.append({"id": "mbed:"+id_, "maker": "Матрас "+M180+" · основание + изголовье · Vente-unique", "name": bn+" + изголовье "+hn,
                "photo": C+himg, "price": round(bp+hp, 2), "old": None, "usd": False, "pfrom": False,
                "note": f"{bp:.2f} + {hp:.2f} €: основание + изголовье".replace(".", ","),
                "url": V+bslug, "links": [{"n": "Изголовье на сайте", "url": V+hslug}],
                "dims": f"{cm(W)} × {cm(bl)} × {cm(hh)} см, Ш × Д × В · матрас {M180}", "W": W, "L": bl, "H": hh,
                "tags": [LIFT, BOU, "Под матрас 180"], "check": False,
                "mat": f"На фото изголовье: букле, {cm(hw)} × {cm(hh)} см, ставится на пол между основанием и стеной. Под ним {bmat}"})
for id_, name, slug, price, W, L, H, tags, mat, img in B160:
    out.append({"id": "mbed:"+id_, "maker": "Матрас "+M160+" · Vente-unique", "name": name, "photo": C+img,
                "price": price, "old": None, "usd": False, "pfrom": False, "url": V+slug,
                "dims": f"{cm(W)} × {cm(L)} × {cm(H)} см, Ш × Д × В · матрас {M160}", "W": W, "L": L, "H": H,
                "tags": [LIFT, BOU]+tags, "check": False, "mat": mat})
assert all(x["W"] <= 1900 for x in out) and len(out) == 20
if sys.argv[1:] == ["js"]:
    print("var MBEDS=" + json.dumps(out, ensure_ascii=False) + ";")
else:
    print(len(out), [x["W"] for x in out])
