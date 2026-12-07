# Источник данных вкладки «Кровать»: python3 tools/bed/beds.py js -> строка var BEDS=… для index.html. Фото берутся прямо с сайтов магазинов.
import json, sys
B = "https://www.beliani.es"
def bel(id_, name, path, price, W, L, H, tags, mat, old=None, pic=None):
    return dict(id=id_, shop="Beliani", name=name, url=B+path, price=price, old=old, W=W, L=L, H=H, tags=tags, mat=mat, src=pic)
LIFT, DRW, SOFT = "Подъёмный механизм", "Выдвижные ящики", "Мягкое изголовье"
P = "https://pictureserver.net/pic_storage/pic/"
items = [
 dict(id="lr1", shop="La Redoute", name="STEEN, фактурная ткань", url="https://www.laredoute.es/ppdp/prod-351218307.aspx", price=580.17, old=699, W=1800, L=2255, H=975, tags=[LIFT, SOFT], mat="Ткань с фактурой, широкое мягкое изголовье 12 см, ящик-короб 142 × 201 × 21,5 см", src="https://cdn.laredoute.com/products/e/9/4/e948aa124814cacbff39e9091ea7d640.jpg"),
 dict(id="lr2", shop="La Redoute", name="STEEN, шенилл", url="https://www.laredoute.es/ppdp/prod-351467868.aspx", price=594.15, old=699, W=1800, L=2255, H=975, tags=[LIFT, SOFT], mat="Шенилл, широкое мягкое изголовье 12 см, ящик-короб 142 × 201 × 21,5 см", src="https://cdn.laredoute.com/products/f/e/5/fe5dd940d436b34d7caf6d9e53bf2ea4.jpg"),
 bel("bl1","VINCENNES, пастельно-розовый бархат","/cama-con-almacenaje-de-terciopelo-rosa-pastel-negro-140-x-200-cm-vincennes.html",539.99,1470,2140,1250,[LIFT,SOFT],"Бархат, изголовье-ракушка 125 см, газлифт, короб 141 × 202 см",pic=P+"19/18/undef_src_sa_picid_837321_x_1000_type_whitesh_image.webp?ver=14"),
 bel("bl2","LUBBON, пастельно-розовый бархат","/cama-con-almacenaje-terciopelo-lubbon-140-x-200-cm-rosa-pastel-337239.html",449.99,1700,2170,1440,[LIFT,SOFT],"Бархат, высокое изголовье с «ушами» 142 см, газлифт, короб 142 × 199 × 23 см",pic=P+"4e/a4/undef_src_sa_picid_833867_x_1000_type_whitesh_image.webp?ver=15"),
 bel("bl3","NOYERS, кремовый бархат, банкетка-сундук","/cama-con-banco-de-almacenaje-blanco-crema-140-x-200-cm-noyers-688625.html",319.99,1700,2470,1320,[SOFT,"Сундук в изножье"],"Бархат, высокое изголовье, банкетка с ящиком в изножье (69 × 29 × 28 см). Под матрасом хранения нет",old=439,pic=P+"52/cb/undef_src_sa_picid_1036497_x_1000_type_whitesh_image.webp?ver=19"),
 bel("bl4","BOUSSE, кремовое буклé","/cama-con-almacenaje-de-boucle-blanco-crema-140-x-200-cm-bousse.html",409.99,1510,2190,790,[LIFT,SOFT],"Буклé, низкое изголовье 79 см, газлифт, короб 141 × 201 × 20 см",pic=P+"b0/58/undef_src_sa_picid_980045_x_1000_type_whitesh_image.webp?ver=8"),
 bel("bl5","LORIENT, зелёное буклé","/cama-con-almacenaje-boucle-lorient-140-x-200-cm-verde-695088.html",339.99,1570,2160,1120,[LIFT,SOFT],"Буклé, изголовье 112 см, газлифт, короб 134 × 202 × 26 см",pic=P+"2b/f8/undef_src_sa_picid_1040285_x_1000_type_whitesh_image.webp?ver=8"),
 bel("bl6","ORBEY, бежевое буклé","/cama-con-almacenaje-boucle-orbey-140-x-200-cm-beige.html",349.99,1570,2120,880,[LIFT,SOFT],"Буклé, изголовье 88 см, газлифт, короб 140 × 200 × 23 см",old=509,pic=P+"e8/2b/undef_src_sa_picid_964432_x_1000_type_whitesh_image.webp?ver=10"),
 bel("bl7","LIEVIN, светло-бежевый бархат, 4 ящика","/cama-con-almacenaje-de-terciopelo-blanco-crema-140-x-200-cm-lievin.html",419.99,1450,2170,1220,[DRW,SOFT],"Бархат, изголовье 117 см, 4 выдвижных ящика по бокам",pic=P+"46/23/undef_src_sa_picid_902390_x_1000_type_whitesh_image.webp?ver=9"),
 bel("bl8","LONZAC, бежевый бархат, ящики","/cama-con-cajones-de-terciopelo-beige-140-x-200-cm-lonzac-661923.html",279.99,1450,2080,None,[DRW,SOFT],"Бархат, низкое изголовье 51 см, выдвижные ящики 57 × 37 × 10 см",pic=P+"1c/2c/undef_src_sa_picid_1014626_x_1000_type_whitesh_image.webp?ver=13"),
 bel("bl9","VION, кремовое буклé","/cama-con-almacenaje-boucle-vion-140-x-200-cm-blanco-crema-696242.html",329.99,1570,2160,1100,[LIFT,SOFT],"Буклé, изголовье 110 см, газлифт, короб 142 × 202 × 26 см",pic=P+"6f/c1/undef_src_sa_picid_1042530_x_1000_type_whitesh_image.webp?ver=6"),
 bel("bl10","AMIENS, бежевая ткань","/cama-con-almacenaje-terciopelo-amiens-140-x-200-cm-beige.html",369.99,1510,2170,1090,[LIFT,SOFT],"Ткань, изголовье 109 см, газлифт, короб 142 × 202 см",pic=P+"d1/be/undef_src_sa_picid_976068_x_1000_type_whitesh_image.webp?ver=9"),
 bel("bl11","DREUX, светло-бежевый бархат","/cama-con-almacenaje-de-tela-beige-claro-140-x-200-cm-dreux-659273.html",399.99,1510,2140,900,[LIFT,SOFT],"Бархат, изголовье 90 см, газлифт, короб 140 × 200 см",old=619,pic=P+"ca/55/undef_src_sa_picid_1012254_x_1000_type_whitesh_image.webp?ver=8"),
 bel("bl12","LAURESSES, светло-бежевая ткань","/cama-con-almacenaje-lauresses-tela-beige-claro-140-x-200-cm-841690.html",319.99,1480,2140,760,[LIFT,SOFT],"Ткань, низкое изголовье 45 см над рамой, газлифт, короб 142 × 201 см",pic=P+"49/78/undef_src_sa_picid_1153484_x_1000_type_whitesh_image.webp?ver=8"),
 bel("bl13","SEZANNE, серо-коричневый бархат","/cama-con-almacenaje-de-terciopelo-gris-pardo-140-x-200-cm-sezanne.html",459.99,1500,2150,1420,[LIFT,SOFT],"Бархат, высокое изголовье 142 см, газлифт, короб 142 × 201 × 29 см",pic=P+"e9/9a/undef_src_sa_picid_892492_x_1000_type_whitesh_image.webp?ver=9"),
 bel("bl14","OLENDON, массив сосны, 2 ящика","/cama-con-2-cajones-madera-de-pino-olendon-140-x-200-cm-marron-728957.html",299.99,1500,2060,820,[DRW],"Массив сосны, 2 ящика 94 × 42 × 12 см в изножье, изголовье деревянное",pic=P+"77/69/undef_src_sa_picid_1068482_x_1000_type_whitesh_image.webp?ver=11"),
]
I = "https://www.ikea.com/es/es/"
def ik(id_, name, slug, price, W, L, H, tags, mat, img, old=None):
    return dict(id=id_, shop="IKEA", name=name, url=I+"p/"+slug, price=price, old=old, W=W, L=L, H=H, tags=tags, mat=mat, src=I+"images/products/"+img+"?f=m")
items += [
 ik("ik1","IDANÄS, белая, 4 ящика","idanas-estructura-cama-con-almacenaje-blanco-80458863/",499,1510,2070,1120,[DRW],"Крашеная плита, 4 больших ящика (93 × 55 × 15 см внутри), классическая филёнка","idanas-estructura-cama-con-almacenaje-blanco__1151017_pe884724_s5.jpg"),
 ik("ik2","TONSTAD, шпон дуба, 4 ящика","tonstad-estructura-cama-con-almacenaje-chapa-roble-10489132/",469,1490,2090,1160,[DRW],"Шпон дуба, 4 ящика (72 × 58 × 13 см внутри)","tonstad-estructura-cama-con-almacenaje-chapa-roble__1259651_pe926748_s5.jpg"),
 ik("ik3","FÅGELFJÄLLET, цвет кости, 4 ящика","fagelfjallet-estructura-cama-con-4-cajones-hueso-luroy-s79620870/",299,1520,2070,1010,[DRW],"Крашеная плита, цвет кости, 4 ящика, 296 л хранения, реечное основание в комплекте","fagelfjallet-estructura-cama-con-4-cajones-hueso-luroy__1514708_pe1012954_s5.jpg"),
 ik("ik4","GULLABERG, белая, 4 ящика","gullaberg-estructura-cama-con-4-cajones-blanco-lonset-s69614742/",469,1510,2080,1130,[DRW],"Массив сосны, белая краска, 4 ящика, 296 л, реечное основание в комплекте","gullaberg-estructura-cama-con-4-cajones-blanco-lonset__1488516_pe1003343_s5.jpg"),
 ik("ik5","MALM, белая, подъёмная","malm-canape-abatible-blanco-90404799/",499,1550,2100,1000,[LIFT],"Плита, белая; короб под всем матрасом 141 × 202 × 27 см","malm-canape-abatible-blanco__0749127_pe745496_s5.jpg"),
 ik("ik6","BRIMNES, белая, ящики и ниша в изголовье","brimnes-estructura-cama-con-almacenamiento-blanco-lonset-s49157457/",398,1460,2340,1110,[DRW,"Полки в изголовье"],"Плита, белая; 4 ящика и изголовье-полка с отделениями (длина 234 см с ним)","brimnes-estructura-cama-con-almacenamiento-blanco-lonset__1151032_pe884763_s5.jpg"),
 ik("ik7","STORKLINTA, белая, 4 ящика","storklinta-estructura-cama-con-4-cajones-blanco-luroy-s69626778/",299,1490,2090,1010,[DRW],"Плита, белая; 4 ящика, 296 л, реечное основание в комплекте","storklinta-estructura-cama-con-4-cajones-blanco-luroy__1542238_pe1018344_s5.jpg"),
 ik("ik8","MALM, белая, 4 ящика","malm-estructura-cama-con-4-cajones-blanco-luroy-s39002437/",259,1560,2090,1000,[DRW],"Плита, белая; 4 ящика на колёсиках (97 × 59 × 15 см внутри)","malm-estructura-cama-con-4-cajones-blanco-luroy__1154393_pe886042_s5.jpg",old=299),
]
out = []
for it in items:
    dims = f"{it['W']//10} × {it['L']/10:g}" + (f" × {it['H']/10:g}" if it['H'] else "") + " см, Ш × Д × В · матрас 140 × 200"
    out.append({"id": "bed:"+it["id"], "maker": "Кровать · "+it["shop"], "name": it["name"], "photo": it["src"],
                "price": it["price"], "old": it["old"], "usd": False, "pfrom": False, "url": it["url"], "dims": dims.replace(".", ","),
                "W": it["W"], "L": it["L"], "H": it["H"], "tags": it["tags"], "check": False, "mat": it["mat"]})
if sys.argv[1:] == ["js"]:
    print("var BEDS=" + json.dumps(out, ensure_ascii=False) + ";")
else:
    print(json.dumps({f"img/bed/{it['id']}.jpg": it["src"] for it in items}, ensure_ascii=False, indent=1))
