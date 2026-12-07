# Источник данных вкладки «Кровать»: python3 tools/bed/beds.py js -> строка var BEDS=… для index.html. Фото берутся прямо с сайтов магазинов.
import json, sys
B = "https://www.beliani.es"
def bel(id_, name, path, price, W, L, H, tags, mat, old=None, pic=None):
    return dict(id=id_, shop="Beliani", name=name, url=B+path, price=price, old=old, W=W, L=L, H=H, tags=tags, mat=mat, src=pic)
LIFT, DRW, SOFT = "Подъёмный механизм", "Выдвижные ящики", "Мягкое изголовье"
P = "https://pictureserver.net/pic_storage/pic/"
items = [
 bel("bl1","VINCENNES, пастельно-розовый бархат","/cama-con-almacenaje-de-terciopelo-rosa-pastel-negro-140-x-200-cm-vincennes.html",539.99,1470,2140,1250,[LIFT,SOFT],"Бархат, изголовье-ракушка 125 см, газлифт, короб 141 × 202 см",pic=P+"19/18/undef_src_sa_picid_837321_x_1000_type_whitesh_image.webp?ver=14"),
 bel("bl4","BOUSSE, кремовое буклé","/cama-con-almacenaje-de-boucle-blanco-crema-140-x-200-cm-bousse.html",409.99,1510,2190,790,[LIFT,SOFT],"Буклé, низкое изголовье 79 см, газлифт, короб 141 × 201 × 20 см",pic=P+"b0/58/undef_src_sa_picid_980045_x_1000_type_whitesh_image.webp?ver=8"),
 bel("bl6","ORBEY, бежевое буклé","/cama-con-almacenaje-boucle-orbey-140-x-200-cm-beige.html",349.99,1570,2120,880,[LIFT,SOFT],"Буклé, изголовье 88 см, газлифт, короб 140 × 200 × 23 см",old=509,pic=P+"e8/2b/undef_src_sa_picid_964432_x_1000_type_whitesh_image.webp?ver=10"),
 bel("bl8","LONZAC, бежевый бархат, ящики","/cama-con-cajones-de-terciopelo-beige-140-x-200-cm-lonzac-661923.html",279.99,1450,2080,None,[DRW,SOFT],"Бархат, низкое изголовье 51 см, выдвижные ящики 57 × 37 × 10 см",pic=P+"1c/2c/undef_src_sa_picid_1014626_x_1000_type_whitesh_image.webp?ver=13"),
 bel("bl9","VION, кремовое буклé","/cama-con-almacenaje-boucle-vion-140-x-200-cm-blanco-crema-696242.html",329.99,1570,2160,1100,[LIFT,SOFT],"Буклé, изголовье 110 см, газлифт, короб 142 × 202 × 26 см",pic=P+"6f/c1/undef_src_sa_picid_1042530_x_1000_type_whitesh_image.webp?ver=6"),
 bel("bl11","DREUX, светло-бежевый бархат","/cama-con-almacenaje-de-tela-beige-claro-140-x-200-cm-dreux-659273.html",399.99,1510,2140,900,[LIFT,SOFT],"Бархат, изголовье 90 см, газлифт, короб 140 × 200 см",old=619,pic=P+"ca/55/undef_src_sa_picid_1012254_x_1000_type_whitesh_image.webp?ver=8"),
 bel("bl12","LAURESSES, светло-бежевая ткань","/cama-con-almacenaje-lauresses-tela-beige-claro-140-x-200-cm-841690.html",319.99,1480,2140,760,[LIFT,SOFT],"Ткань, низкое изголовье 45 см над рамой, газлифт, короб 142 × 201 см",pic=P+"49/78/undef_src_sa_picid_1153484_x_1000_type_whitesh_image.webp?ver=8"),
]
items += [
 bel("bl15","GENAS, бежевая ткань, без изголовья","/cama-con-almacenaje-sin-cabecero-tela-genas-140-x-200-cm-beige-732243.html",319.99,1560,2140,320,[LIFT,"Без изголовья"],"Ткань, газлифт, короб 142 × 202 × 25 см; изголовье можно сделать мягкими панелями на стене",old=439,pic=P+"71/a4/undef_src_sa_picid_1070242_x_1000_type_whitesh_image.webp?ver=10"),
 bel("bl16","DINAN, кремовое буклé, без изголовья","/cama-con-almacenaje-de-boucle-blanco-crema-140-x-200-cm-dinan.html",319.99,1490,2140,310,[LIFT,"Без изголовья"],"Буклé, газлифт, короб 142 × 202 × 21 см",pic=P+"e1/32/undef_src_sa_picid_903679_x_1000_type_whitesh_image.webp?ver=22"),
 bel("bl17","LA ROCHELLE, светло-серая ткань, 2 ящика","/cama-tapizada-con-almacenaje-gris-claro-140x200-cm-la-rochelle.html",339.99,1530,2130,1090,[DRW,SOFT],"Ткань, стёганое изголовье 105 см, 2 ящика 75 × 57 × 12 см в изножье",pic=P+"e4/55/undef_src_sa_picid_745663_x_1000_type_whitesh_image.webp?ver=39"),
 bel("bl18","BLAGNAC, светло-серая ткань","/cama-con-almacenaje-de-tela-gris-claro-140-x-200-cm-blagnac.html",489.99,1560,2280,980,[LIFT,SOFT],"Ткань, изголовье 98 см толщиной 16 см, газлифт, короб 142 × 202 × 14 см",pic=P+"9b/b1/undef_src_sa_picid_1009315_x_1000_type_whitesh_image.webp?ver=18"),
]
V = "https://www.vente-unique.es/p/"
C = "https://cdn1.vente-unique.com/thumbnails/product/"
def vu(id_, name, slug, price, W, L, H, tags, mat, img, old=None):
    return dict(id=id_, shop="Vente-unique", name=name, url=V+slug, price=price, old=old, W=W, L=L, H=H, tags=tags, mat=mat, src=C+img)
items += [
 vu("vu1","YRENE, бежевый шенилл","yrene-canape-abatible-140-x-200-cm-en-chenilla-beige-yrene",239.99,1510,2140,900,[LIFT,SOFT],"Шенилл, подъёмное основание с ламелями, короб под всем матрасом","5022/5022168/large/0/68573544.webp"),
 vu("vu2","SARANELI, бежевая стёганая ткань","saraneli-canape-abatible-140-x-200-cm-tela-beige-saraneli",269.99,1480,2130,1030,[LIFT,SOFT],"Ткань со стёжкой, ткань OEKO-TEX, подъёмное основание","4825/4825183/large/0/66028321.webp"),
 vu("vu3","LIRIMO, кремовое буклé","lirimo-canape-abatible-140-x-200-cm-tela-boucle-crema-lirimo",259.99,1560,2140,1110,[LIFT,SOFT],"Буклé, ткань OEKO-TEX, подъёмное основание","4825/4825175/large/0/68977081.webp"),
 vu("vu4","VALME, кремовый вельвет","valme-canape-abatible-140-x-200-cm-pana-crema-valme",339.99,1490,2150,880,[LIFT,SOFT],"Вельвет, подъёмное основание","5061/5061871/large/0/67076921.webp"),
 vu("vu5","DILUDO, бежевая стёганая ткань","diludo-canape-abatible-140-x-200-cm-tela-beige-diludo",369.99,1570,2210,1020,[LIFT,SOFT],"Ткань со стёжкой, подъёмное основание, 26 ламелей","4825/4825161/large/0/67112480.webp"),
 vu("vu6","Бежевый бархат, 4 ящика, без изголовья","cama-tapizada-140-x-200-cm-con-4-cajones-sin-cabecero-terciopelo-beige",282.99,1490,2180,350,[DRW,"Без изголовья"],"Бархат, 4 выдвижных ящика (продавец-партнёр площадки)","3360/3360587/large/0/38493388.webp"),
 vu("vu7","Бежевая платформа, 2 ящика, без изголовья","cama-tapizada-de-140-x-200-cm-plataforma-con-2-cajones-sin-cabecero-color-beige",230.56,1410,2030,300,[DRW,"Без изголовья"],"Ткань, низкая платформа, 2 ящика (продавец-партнёр площадки)","4511/4511413/large/0/53352729.webp"),
 vu("vu8","Бежевый бархат, ящики на колёсиках","cama-tapizada-para-adulto-140-x-200-cm-con-cajones-con-ruedas-de-terciopelo-color-beige-sin-colchon",263.99,1520,2110,1040,[DRW,SOFT],"Бархат, выдвижные ящики на колёсиках (продавец-партнёр площадки)","4382/4382478/large/0/51776332.webp"),
 vu("vu9","Бежевый бархат, 2 ящика","cama-tapizada-de-140-x-200-cm-con-2-cajones-ajustables-terciopelo-frances-beige-colchon-no-incluido",247.99,1450,2105,970,[DRW,SOFT],"Бархат, 2 ящика (продавец-партнёр площадки)","5292/5292254/large/0/70912775.webp"),
 vu("vu10","Бежевый бархат, подъёмная","cama-de-140-x-200-cm-con-canape-estructura-de-cama-con-cabecero-terciopelo-beige",223.19,1450,2120,1070,[LIFT,SOFT],"Бархат, подъёмное основание (продавец-партнёр площадки)","4509/4509156/large/0/53326498.webp"),
]
# Дополнительно: испанские стандарты 135 и 150 (в конце вкладки)
NB = "Без изголовья"
items += [
 dict(id="es1", shop="Sklum", mat_size="135 × 190", name="LOREA, шенилл цвета топлёного молока", url="https://www.sklum.com/es/comprar-camas/177333-cama-con-canape-abatible-tapizada-lorea.html?id_c=433505", price=309.95, old=329.95, W=1450, L=2060, H=None, tags=[LIFT, SOFT], mat="Шенилл, подъёмное основание. Есть цвет шалфей", src="https://cdn.sklum.com/es/4995507-large_default/cama-con-canape-abatible-tapizada-lorea.jpg"),
 dict(id="es2", shop="Sklum", mat_size="150 × 190", name="LOREA, шенилл цвета топлёного молока", url="https://www.sklum.com/es/comprar-camas/177333-cama-con-canape-abatible-tapizada-lorea.html?id_c=433513", price=364.95, old=None, W=1600, L=2060, H=None, tags=[LIFT, SOFT], mat="Шенилл, подъёмное основание. Есть цвет шалфей", src="https://cdn.sklum.com/es/4995691-large_default/cama-con-canape-abatible-tapizada-lorea.jpg"),
 dict(id="es3", shop="Sklum", mat_size="135 × 190", name="WINSELET, молочный «барашек»", url="https://www.sklum.com/es/comprar-camas/168732-cama-con-canape-abatible-en-tela-winselet.html?id_c=609872", price=289.95, old=429.95, W=1550, L=2130, H=1000, tags=[LIFT, SOFT], mat="Ткань «барашек», изголовье 100 см, подъёмное основание", src="https://cdn.sklum.com/es/4865405-large_default/cama-con-canape-abatible-en-tela-winselet.jpg"),
 dict(id="es4", shop="Kave Home", mat_size="150 × 200", name="NELZI, кремовый шенилл, без изголовья", url="https://kavehome.com/es/es/p/canape-abatible-desenfundable-nelzi-chenilla-crudo-para-colchon-de-150-x-200-cm-fsc-100", price=649, old=None, W=1600, L=2100, H=330, tags=[LIFT, NB, "Чехол снимается"], mat="Шенилл, съёмный чехол, короб 144 × 194 × 28 см", src="https://d.media.kavehome.com/image/upload/v1761907902/products/N02721NR39_1V01.jpg"),
 dict(id="es5", shop="Kave Home", mat_size="150 × 190", name="MATTERS, бежевый, без изголовья", url="https://kavehome.com/es/es/p/canape-abatible-matters-beige-para-colchon-de-150-x-190-cm", price=729, old=None, W=1500, L=1900, H=360, tags=[LIFT, NB, "Чехол снимается"], mat="Ткань с защитой от пятен, съёмный чехол, короб 144 × 184 × 28 см", src="https://d.media.kavehome.com/image/upload/v1732021094/products/D082VA12_1V01.jpg"),
 dict(id="es6", shop="Vente-unique", mat_size="150 × 190", name="Descansin, бежевый, без изголовья", url="https://www.vente-unique.es/p/canape-abatible-150-x-190-cm-color-beige-con-subida-a-domicilio-reforzado-gran-almacenaje-descansin", price=379, old=None, W=1500, L=1900, H=380, tags=[LIFT, NB], mat="Тканевая обивка, усиленный короб; доставка с подъёмом в квартиру", src="https://cdn1.vente-unique.com/thumbnails/product/3885/3885314/large/0/49186278.webp"),
]
out = []
for it in items:
    dims = f"{it['W']/10:g} × {it['L']/10:g}" + (f" × {it['H']/10:g}" if it['H'] else "") + " см, Ш × Д × В · матрас "+it.get("mat_size","140 × 200")
    out.append({"id": "bed:"+it["id"], "maker": ("Кровать · " if "mat_size" not in it else "Матрас "+it["mat_size"]+" · ")+it["shop"], "name": it["name"], "photo": it["src"],
                "price": it["price"], "old": it["old"], "usd": False, "pfrom": False, "url": it["url"], "dims": dims.replace(".", ","),
                "W": it["W"], "L": it["L"], "H": it["H"], "tags": it["tags"], "check": False, "mat": it["mat"]})
if sys.argv[1:] == ["js"]:
    print("var BEDS=" + json.dumps(out, ensure_ascii=False) + ";")
else:
    print(json.dumps({f"img/bed/{it['id']}.jpg": it["src"] for it in items}, ensure_ascii=False, indent=1))
