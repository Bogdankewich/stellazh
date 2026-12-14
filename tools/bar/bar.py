# Источник данных вкладки «Барные стулья»: python3 tools/bar/bar.py js -> строка var BARS=… для index.html.
# Ориентир — GINETTE из Maisons du Monde (фото Алекса 14.12): чаша из светлой ткани, тонкие латунные ножки с подножкой, сиденье 65 см.
# Нужно: латунь/золото, светлая ткань, только барная высота. Сначала Vente-unique; в букле с золотыми ножками там мало,
# поэтому добавлены бархат и Maisons du Monde (сам GINETTE, WARREN и два бархатных стула партнёра Tectake).
import json, sys
V = "https://www.vente-unique.es/p/"
C = "https://cdn1.vente-unique.com/thumbnails/product/"
M = "https://www.maisonsdumonde.com/ES/es/p/"
MI = "https://medias.maisonsdumonde.com/image/upload/ar_1:1,c_fill,f_auto,q_auto,w_1000/v1/img/"
MK = "https://medias.maisonsdumonde.com/images/ar_1:1,c_pad,f_auto,q_auto,w_1000/v1/mkp/"

LEG4, ONE = "4 ножки с подножкой", "Одна опора, высота регулируется"
BOU, WOV, VEL = "Букле", "Рогожка / текстура", "Бархат"
def h(sh): return "Под остров: сиденье 63–69 см" if sh < 70 else "Барная: сиденье 73–80 см"

# (id, shop, name, url, price, old, pack, W, D, H, seat, tags, mat, photo, vars)
# pack = сколько стульев за цену; vars = [(n, url, price, old, photo, mat)]
B = [
 ("ginette","MdM","GINETTE — тот, что на фото",M+"taburete-alto-de-tela-beige-y-acero-dorado-de-65-cm-ginette-249742.htm",119,None,1,47,51,92.5,65,[LEG4,WOV],
  "Ткань и сталь под латунь, подлокотники-чаша. Ориентир", MI+"taburete-alto-de-tela-beige-y-acero-dorado-de-65-cm-1000-12-11-249742_1.jpg",
  [("Белое букле",M+"taburete-alto-de-tejido-de-rizo-blanco-y-acero-dorado-de-65-cm-ginette-216083.htm",119,None,MI+"taburete-alto-de-tejido-de-rizo-blanco-y-acero-dorado-de-65-cm-1000-13-13-216083_1.jpg","Букле (ткань с завитком), сталь под латунь")]),
 ("altinam","VU","ALTINAM, букле",V+"juego-de-2-taburetes-de-bar-de-tela-rizada-y-metal-dorado-crema-altinam-de-pascal-morabito",199.99,None,2,52,52.5,101,78,[LEG4,BOU],
  "Букле, кремовый, металл под золото с подножкой. Дизайн Pascal Morabito", C+"1201/1201443/large/0/67118360.webp",None),
 ("rodeo","VU","RODEO, кремовая ткань",V+"silla-de-bar-de-diseno-color-crema-con-estructura-de-metal-dorado-rodeo",159,None,1,59,50,101,75,[LEG4,WOV],
  "Кремовая ткань, золотой металл (продавец-партнёр площадки)", C+"3546/3546612/large/0/66237240.webp",None),
 ("mina","VU","MINA II, букле",V+"conjunto-de-2-sillas-de-bar-mina-ii-boucle-beige",259.99,None,2,46,46,98,75,[LEG4,BOU],
  "Букле, светлый беж. Ножки светлые, цвета шампань, а не яркая латунь (Beliani)", C+"3871/3871052/large/0/65715413.webp",None),
 ("alaska","VU","ALASKA B, кремовая ткань",V+"taburete-de-bar-alaska-b-color-crema-juego-de-2-unidades-en-hierro-y-poliester-diseno-moderno-con-altura-de-asiento-de-77-cm-coleccion-moderna",185.17,None,2,55,58,106,77,[LEG4,WOV],
  "Полиэстер, крем, железные ножки цвета шампань с подножкой (продавец-партнёр площадки)", C+"4625/4625201/large/0/64846205.webp",None),
 ("warren","MdM","WARREN, бежевая ткань",M+"taburete-alto-de-tela-beige-y-hierro-dorado-de-66-cm-warren-231061.htm",279,None,1,55,56.5,91,66,[LEG4,WOV],
  "Бежевая ткань, железо под золото, приходит собранным", MI+"taburete-alto-de-tela-beige-y-hierro-dorado-de-66-cm-1000-14-26-231061_1.jpg",None),
 ("melbourne","VU","MELBOURNE, бархат",V+"juego-de-2-taburetes-de-bar-melbourne-terciopelo-y-metal-dorado-beige",179.99,None,2,51,58,95,66.5,[LEG4,VEL],
  "Бархат, беж, металл под золото", C+"128/128843/large/0/71334369.webp",None),
 ("polpona","VU","POLPONA, бархат",V+"lote-de-2-taburetes-de-bar-de-terciopelo-y-metal-dorado-beige-polpona",199.99,None,2,44,56,96.5,69.5,[LEG4,VEL],
  "Бархат, беж, металл под золото", C+"559/559947/large/0/67161411.webp",None),
 ("teoto","VU","VALORA TEOTO, бархат",V+"taburete-valora-teoto-de-terciopelo-beige-con-patas-doradas-para-cocina-x2",138.90,None,2,43.5,49,102,76,[LEG4,VEL],
  "Бархат, беж, золотые ножки (продавец-партнёр площадки). В отзыве: высоковат для кухонного острова", C+"4799/4799381/large/0/66590810.webp",None),
 ("badia","VU","VALORA BADIA, бархат",V+"valora-badia-taburete-terciopelo-beige-patas-doradas",121.15,None,1,56,56,94,66.5,[LEG4,VEL],
  "Бархат, беж, золотые ножки (продавец-партнёр площадки). На сайте размеры 84 × 56 × 56 — похоже, ошибка; сколько стульев за цену, тоже уточнить", C+"4799/4799396/large/0/58832544.webp",None),
 ("luana","MdM","LUANA, бархат",M+"2-taburetes-altos-aterciopelados-de-51-x-60-x-106-cm-crema-oro-luana-M25044134.htm",106.99,None,2,51,60,106,76,[LEG4,VEL],
  "Бархат, крем, сталь под золото (Tectake, партнёр Maisons du Monde)", MK+"M25044134_1/2-taburetes-altos-aterciopelados-de-51-x-60-x-106-cm-crema-oro.jpg",None),
 ("avane","MdM","AVANE, бархат",M+"set-de-2-taburetes-altos-de-terciopelo-48-5-x-57-x-108-cm-crema-oro-avane-M25034800.htm",115.99,None,2,48.5,57,108,76.5,[LEG4,VEL],
  "Бархат, крем, сталь под золото (Tectake, партнёр Maisons du Monde)", MK+"M25034800_1/set-de-2-taburetes-altos-de-terciopelo-48-5-x-57-x-108-cm-crema-oro.jpg",None),
 ("loly","VU","LOLY, букле",V+"loly-lote-de-2-taburetes-de-bar-de-tela-rizada-y-metal-dorado-altura-ajustable-blanco-loly",149.99,None,2,47.5,55,117,83,[ONE,BOU],
  "Букле, белый, золотая опора, высота регулируется", C+"2959/2959897/large/0/67161404.webp",None),
 ("izalba","VU","IZALBA, фактурная ткань",V+"izalba-pack-de-2-taburetes-de-bar-en-tela-texturizada-y-metal-dorado-beige-izalba",159.99,None,2,48,54,94,64,[ONE,WOV],
  "Фактурная ткань, беж, золотая опора, вращается, сиденье 64–85 см", C+"4954/4954816/large/0/70712466.webp",None),
 ("tavoa","VU","TAVOA, бархат",V+"tavoa-juego-de-2-taburetes-de-bar-en-terciopelo-y-metal-dorado-altura-ajustable-beige-tavoa",179.99,None,2,50,53,108,64,[ONE,VEL],
  "Бархат, беж, золотая опора, высота регулируется", C+"4087/4087081/large/0/68008566.webp",None),
 ("lomya","VU","LOMYA, бархат, плетёная спинка",V+"lomya-set-de-2-taburetes-de-bar-de-terciopelo-y-metal-dorado-altura-ajustable-beige-lomya",169.99,179.99,2,51.5,50,99,83,[ONE,VEL],
  "Бархат, беж, спинка плетёная, золотая опора, высота регулируется", C+"2959/2959898/large/0/66998159.webp",None),
 ("elegano","VU","ELEGANO, бархат, плетёная спинка",V+"elegano-conjunto-de-2-taburetes-altos-de-terciopelo-y-metal-dorado-altura-ajustable-beige-elegano",169.99,None,2,55,58,107,83,[ONE,VEL],
  "Бархат, беж, плетёная спинка, золотая опора, высота регулируется", C+"4815/4815522/large/0/68384480.webp",None),
 ("perlanita","VU","PERLANITA, бархат",V+"perlanita-taburete-de-bar-de-terciopelo-y-metal-dorado-altura-ajustable-beige-perlanita-de-pascal-morabito",69.99,79.99,1,54.5,52.5,85.5,67.5,[ONE,VEL],
  "Бархат, беж, золотая опора, вращается, сиденье 67,5–87,5 см. Дизайн Pascal Morabito", C+"2161/2161115/large/0/66998157.webp",None),
 ("doraliz","VU","DORALIZ, бархат",V+"doraliz-conjunto-de-2-taburetes-de-bar-de-terciopelo-y-metal-dorado-altura-regulable-beige-doraliz",94.99,None,2,54,52,105,63,[ONE,VEL],
  "Бархат, беж, золотая опора, вращается, сиденье 63–80 см", C+"3915/3915635/large/0/61063401.webp",None),
 ("marfil","VU","Слоновая кость, бархат, вращается",V+"juego-de-2-taburetes-de-bar-giratorios-en-terciopelo-altura-regulable-marfil-y-dorado",125.99,None,2,54,46,97,79,[ONE,VEL],
  "Бархат цвета слоновой кости, золотая опора, вращается (продавец-партнёр площадки)", C+"4854/4854594/large/0/71333926.webp",None),
]

CHECK = {"badia"}
SHOP = {"VU": "Vente-unique", "MdM": "Maisons du Monde"}
def cm(v): return f"{v:g}".replace(".", ",")
def pk(n): return "цена за 1 стул" if n == 1 else f"цена за {n} стула"
out = []
for id_, shop, name, url, price, old, pack, W, D, H, sh, tags, mat, photo, vars_ in B:
    dims = f"{cm(W)} × {cm(D)} × {cm(H)} см, Ш × Г × В · сиденье {cm(sh)} см"
    m = mat + ". " + pk(pack).capitalize()
    it = {"id": "bar:" + id_, "maker": "Барный стул · " + SHOP[shop], "name": name, "photo": photo, "price": price, "old": old,
          "usd": False, "pfrom": False, "url": url, "dims": dims, "W": round(W*10), "H": round(H*10),
          "tags": [h(sh)] + tags, "check": id_ in CHECK, "mat": m}
    if vars_:
        base = "Беж" if id_ == "ginette" else "Основной"
        it["vars"] = [{"n": base, "photo": photo, "price": price, "old": old, "url": url, "mat": m, "dims": dims}] + \
            [{"n": n, "photo": ph, "price": pr, "old": ol, "url": u, "mat": mt + ". " + pk(pack).capitalize(), "dims": dims} for n, u, pr, ol, ph, mt in vars_]
    out.append(it)
if sys.argv[1:] == ["js"]:
    print("var BARS=" + json.dumps(out, ensure_ascii=False) + ";")
else:
    print(len(out))
