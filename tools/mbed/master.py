# Источник данных вкладок «Мастер: основание», «Мастер: изголовье», «Мастер: готовые»: python3 tools/mbed/master.py js -> var MBASE, MHEAD, MREADY для index.html.
# Всё с vente-unique.es, фото прямо с CDN магазина. Бриф Alex (14.12): матрас 180 × 200, подъёмный механизм, кровать не шире 190 см.
# Готовые кровати 180 × 200 с мягким изголовьем шириной до 190 см на сайте есть только в обычной ткани (SARANELI 188, NAYOLA 189,
# RIBIOLA 188, PACURO 188, JUSTANI 190); в букле все шире (195–246). Поэтому основание и изголовье выбираются раздельно, на двух вкладках.
# Цвета одного изделия собраны на одной карточке (поле vars, переключатель на карточке; к голосу сохраняется выбранный цвет).
# Не подошли по ширине изголовья VORIOTA 195, FORIOSY 201, PANIOTI 195, MASSIMO 193 см; основания NULOX 192, LELINA 196, KARESO 201 см.
import json, sys
V = "https://www.vente-unique.es/p/"
C = "https://cdn1.vente-unique.com/thumbnails/product/"
def cm(v): return f"{v/10:g}".replace(".", ",")

# Основания 180 × 200 с газлифтом: (id, название, ширина, длина, высота мм, описание, [(цвет, slug, цена, фото)])
BASES = [
 ("firmeo","FIRMEO (YSMÉE)",1880,2110,300,"Мягкое основание, газлифт, короб 180 × 200 × 27 см",[
   ("Бежевая фактурная ткань","firmeo-somier-con-arcon-180-x-200-cm-en-tela-texturizada-beige-firmeo-de-ysmee",229.99,"4582/4582715/large/0/67983723.webp"),
   ("Бежевый вельвет","firmeo-somier-con-arcon-180-x-200-cm-de-pana-beige-firmeo-de-ysmee",249.99,"4582/4582713/large/0/67983732.webp"),
   ("Серо-коричневый шенилл","firmeo-somier-con-arcon-180-x-200-cm-en-chenilla-topo-firmeo-de-ysmee",249.99,"4916/4916661/large/0/68415519.webp"),
   ("Зелёная фактурная ткань","firmeo-somier-con-arcon-180-x-200-cm-en-tela-texturizada-verde-firmeo-de-ysmee",249.99,"4582/4582717/large/0/67798932.webp")]),
 ("hestia","HESTIA (YSMÉE)",1800,2000,300,"Ровно 180 × 200 см, газлифт, два короба 85 × 185 × 25 см (поднимаются по половинам), сделано в Европе",[
   ("Кремовый","hestia-canape-abatible-180-x-200-cm-crema-de-ysmee-hestia",519.99,"5058/5058521/large/0/68573682.webp"),
   ("Светлое дерево","canape-abatible-hestia-de-dreamea-play-natural-claro-180-x-200-cm",569.99,"139/139561/large/0/34420322.webp"),
   ("Белый матовый","canape-abatible-hestia-de-dreamea-play-blanco-mate-180-x-200-cm",569.99,"139/139563/large/0/34420317.webp"),
   ("Чёрный матовый","canape-abatible-hestia-de-dreamea-play-negro-mate-180-x-200-cm",569.99,"139/139569/large/0/34424219.webp")]),
 ("salita","SALITA (YSMÉE)",1790,2010,372,"Газлифт, короб 967 л и открытые полки в изножье, сделано в Европе",[
   ("Светлое дерево","salita-somier-con-arcon-180-x-200-cm-con-almacenamiento-color-natural-claro-salita-de-ysmee",379.99,"5005/5005641/large/0/68415361.webp")]),
 ("taliso","TALISO (YSMÉE)",1800,2010,360,"Рама из массива липы, газлифт, короб 1132 л, сделано в Европе",[
   ("Светлое дерево","taliso-canape-abatible-180-x-200-cm-con-madera-maciza-color-natural-claro-taliso-de-ysmee",399.99,"5029/5029104/large/0/68829908.webp")]),
 ("airbox","AIRBOX (Pikolin)",1800,2000,320,"Деревянный короб высотой 32 см, ровно 180 × 200 см, подъём на газлифтах",[
   ("Светлое дерево","canape-abatible-pikolin-airbox-de-madera-180-x-200-cm-32-cm-natural",870.00,"5231/5231025/large/0/70312413.webp"),
   ("Белый","canape-abatible-pikolin-airbox-180-x-200-cm-blanco-32-cm-de-alto",870.00,"5231/5231086/large/0/70311962.webp"),
   ("Венге","canape-abatible-pikolin-airbox-180-x-200-cm-wengue-32-cm-de-altura",870.00,"5231/5231128/large/0/70312218.webp")]),
 ("descansin","Усиленное основание (Descansin)",1800,2000,380,"Испанский канапе: ровно 180 × 200 см, высота 38 см, газлифт, большой короб, подъём в квартиру включён",[
   ("Бежевый","canape-abatible-180-x-200-cm-color-beige-con-subida-a-domicilio-reforzado-gran-almacenaje-descansin",519.00,"3885/3885325/large/0/49186356.webp"),
   ("Белый","canape-abatible-180-x-200-cm-color-blanco-con-subida-a-domicilio-reforzado-gran-almacenaje-descansin",519.00,"3885/3885327/large/0/49186404.webp"),
   ("Вишня","canape-abatible-180-x-200-cm-color-cerezo-con-subida-a-domicilio-reforzado-gran-almacenaje-descansin",519.00,"3885/3885322/large/0/49186308.webp"),
   ("Шоколад","canape-abatible-180-x-200-cm-color-chocolate-con-subida-a-domicilio-reforzado-gran-almacenaje-descansin",519.00,"3885/3885331/large/0/49186464.webp")]),
]
BOU, FAB, VEL = "Букле", "Ткань", "Бархат"
S2920 = "приходит собранным, ставится на пол между основанием и стеной"
# Изголовья не шире 190 см: (id, название, ткань-тег или None, ширина, высота мм, описание, [(цвет, slug, цена, фото)])
HEADS = [
 ("francesco","FRANCESCO, капитоне",None,1845,1250,"Стёжка капитоне, ставится на пол между основанием и стеной",[
   ("Белое букле","francesco-cabecero-capitone-180-cm-tela-boucle-blanco-francesco",169.99,"4181/4181663/large/0/65537430.webp"),
   ("Бежевая ткань","francesco-cabecero-capitone-180-cm-tela-beige-francesco",169.99,"2775/2775173/large/0/65537434.webp"),
   ("Светло-серая ткань","francesco-cabecero-capitone-180-cm-tela-gris-claro-francesco",169.99,"2775/2775177/large/0/65537426.webp"),
   ("Серая ткань","francesco-cabecero-capitone-180-cm-tela-gris-francesco",169.99,"2775/2775175/large/0/65537707.webp"),
   ("Оливковая ткань","francesco-cabecero-capitone-180-cm-tela-verde-oliva-francesco",129.99,"4170/4170975/large/0/59470611.webp")]),
 ("bcp","Букле, капитоне",BOU,1800,1200,"Букле, стёжка капитоне, "+S2920,[
   ("Светло-бежевое","cabecero-acolchado-de-180-cm-tejido-rizado-beige-claro",369.00,"2920/2920159/large/0/70581979.webp"),
   ("Терракота","cabecero-acolchado-de-180-cm-tejido-rizado-terracota",369.00,"2920/2920166/large/0/70598268.webp"),
   ("Серое","cabecero-acolchado-de-180-cm-tejido-rizado-gris",369.00,"2920/2920329/large/0/70581784.webp"),
   ("Чёрное","cabecero-acolchado-de-180-cm-tejido-rizado-negra",369.00,"2920/2920333/large/0/70597675.webp")]),
 ("btp","Букле, гладкое",BOU,1800,1200,"Букле, гладкая панель, "+S2920,[
   ("Светло-бежевое","cabecero-tapizado-de-180-cm-tejido-rizado-beige-claro",289.99,"2920/2920253/large/0/70631376.webp"),
   ("Терракота","cabecero-tapizado-180-cm-tejido-rizado-terracota",289.99,"2920/2920379/large/0/70631267.webp"),
   ("Чёрное","cabecero-tapizado-de-180-cm-tejido-rizado-negra",289.99,"2920/2920176/large/0/70597825.webp")]),
 ("bln","Букле, вертикальные швы",BOU,1800,1200,"Букле, вертикальные швы, "+S2920,[
   ("Светло-бежевое","cabecero-180-cm-lines-tejido-rizado-beige-claro",369.00,"2920/2920443/large/0/70631476.webp"),
   ("Терракота","cabecero-180-cm-lines-tejido-rizado-terracota",369.00,"2920/2920366/large/0/70598129.webp"),
   ("Чёрное","cabecero-180-cm-lines-tejido-rizado-negra",369.00,"2920/2920320/large/0/70597822.webp")]),
 ("vcp","Бархат, капитоне",VEL,1800,1200,"Бархат, стёжка капитоне, "+S2920,[
   ("Светло-серый","cabecero-acolchado-de-180-cm-tela-de-terciopelo-gris-claro",369.00,"2920/2920148/large/0/70598166.webp"),
   ("Тауп","cabecero-acolchado-de-180-cm-tela-de-terciopelo-color-topo",369.00,"2920/2920257/large/0/70627018.webp"),
   ("Зелёный","cabecero-acolchado-de-180-cm-tela-de-terciopelo-verde",369.00,"2920/2920173/large/0/70582134.webp"),
   ("Морская волна","cabecero-acolchado-de-180-cm-tela-de-terciopelo-azul-oceano",369.00,"2920/2920228/large/0/70582204.webp"),
   ("Антрацит","cabecero-acolchado-de-180-cm-tela-de-terciopelo-gris-antracita",369.00,"2920/2920263/large/0/70598299.webp")]),
 ("vln","Бархат, вертикальные швы",VEL,1800,1200,"Бархат, вертикальные швы, "+S2920,[
   ("Тауп","cabecero-180-cm-lines-tela-terciopelo-taupe",369.00,"2920/2920347/large/0/70581965.webp"),
   ("Светло-серый","cabecero-180-cm-lines-tela-terciopelo-gris-claro",369.00,"2920/2920356/large/0/70582027.webp")]),
 ("vtp","Бархат, гладкое",VEL,1800,1200,"Бархат, гладкая панель, "+S2920,[
   ("Зелёный","cabecero-tapizado-180-cm-tela-terciopelo-verde",289.99,"2920/2920224/large/0/70582005.webp")]),
 ("ncp","Рогожка, капитоне",FAB,1800,1200,"Ткань-рогожка (панама), стёжка капитоне, "+S2920,[
   ("Светло-бежевая","cabecero-acolchado-de-180-cm-tela-de-lona-natte-beige-claro",369.00,"2920/2920171/large/0/70581792.webp"),
   ("Жжёный беж","cabecero-acolchado-180-cm-tela-natte-marron-beige",369.00,"2920/2920245/large/0/70624011.webp"),
   ("Морская волна","cabecero-acolchado-de-180-cm-tela-natte-azul-oceano",369.00,"2920/2920278/large/0/70631179.webp"),
   ("Антрацит","cabecero-acolchado-180-cm-tela-natte-gris-antracita",369.00,"2920/2920139/large/0/70631145.webp"),
   ("Чёрная","cabecero-acolchado-de-180-cm-tela-de-lona-natte-negra",369.00,"2920/2920120/large/0/70597805.webp")]),
 ("nln","Рогожка, вертикальные швы",FAB,1800,1200,"Ткань-рогожка (панама), вертикальные швы, "+S2920,[
   ("Светло-бежевая","cabecero-180-cm-lines-tela-natte-beige-claro",369.00,"2920/2920195/large/0/70617805.webp"),
   ("Хаки","cabecero-180-cm-lines-tela-natte-verde-caqui",369.00,"2920/2920140/large/0/70627632.webp")]),
 ("ntp","Рогожка, гладкое",FAB,1800,1200,"Ткань-рогожка (панама), гладкая панель, "+S2920,[
   ("Жжёный беж","cabecero-tapizado-180-cm-tela-natte-marron-beige",289.99,"2910/2910547/large/0/70598329.webp")]),
 ("hermine","HERMINE",VEL,1800,1100,"Бархат, ставится на пол между основанием и стеной",[
   ("Бежевый","hermine-cabecero-180-cm-terciopelo-beige-hermine",109.99,"4164/4164884/large/0/65537719.webp"),
   ("Тауп","hermine-cabecero-180-cm-terciopelo-topo-hermine",109.99,"4164/4164883/large/0/65537759.webp"),
   ("Зелёный","hermine-cabecero-180-cm-terciopelo-verde-hermine",109.99,"4164/4164882/large/0/65538047.webp"),
   ("Тёмно-серый","hermine-cabecero-180-cm-terciopelo-gris-oscuro-hermine",99.99,"4164/4164885/large/0/65537763.webp")]),
 ("damado","DAMADO (Pascal Morabito)",FAB,1900,940,"Фактурная ткань, объёмные валики, ровно 190 см",[
   ("Бежевый","damado-cabecero-180-cm-tejido-texturizado-beige-damado-de-pascal-morabito",159.99,"4019/4019353/large/0/65537715.webp"),
   ("Оливковый","damado-cabecero-180-cm-tejido-texturizado-verde-oliva-damado",159.99,"4812/4812501/large/0/67843489.webp")]),
 ("rivadio","RIVADIO, вертикальные швы",FAB,1900,1100,"Ткань (полиэстер с нейлоном), ровно 190 см",[
   ("Бежевый","rivadio-cabecero-con-costura-vertical-180-cm-tela-beige-rivadio",139.99,"4839/4839385/large/0/67126513.webp")]),
 ("tahime","TAHIME, съёмный чехол",FAB,1900,1100,"80 % хлопок, 20 % лён, чехол снимается, ровно 190 см",[
   ("Бежевый","tahime-cabecero-desenfundable-190-cm-algodon-y-lino-beige-tahime",139.99,"4164/4164886/large/0/65536634.webp")]),
 ("chesma","CHESMA, съёмный чехол",FAB,1900,1100,"80 % хлопок, 20 % лён, чехол снимается, ровно 190 см",[
   ("Бежевый с чёрным","chesma-cabecero-desenfundable-180-cm-algodon-y-lino-beige-y-negro-chesma",139.99,"4794/4794093/large/0/65536609.webp")]),
 ("alvise","ALVISE, гвоздики по краю",FAB,1900,1150,"Полиэстер под лён, декоративные гвоздики, ровно 190 см",[
   ("Бежевый","alvise-cabecero-con-tachuelas-180-cm-tela-efecto-lino-beige-alvise",109.99,"4181/4181662/large/0/65536606.webp")]),
 ("irsita","IRSITA с подсветкой",FAB,1900,1100,"Фактурная ткань, LED-подсветка, ровно 190 см",[
   ("Бежевый","irsita-cabecero-con-leds-180-cm-tela-texturizada-beige-irsita",149.99,"4839/4839388/large/0/67126887.webp")]),
 ("ferrara","FERRARA (Moonia)",FAB,1900,1200,"Ткань Acualine, отталкивает воду и пятна, ровно 190 см (продавец-партнёр площадки)",[
   ("Бежевый","cabecero-tapizado-ferrara-acualine-190x120x8-cm-moonia",249.00,"5195/5195026/large/0/68350653.webp")]),
 ("capri","CAPRI (Moonia)",FAB,1900,1200,"Ткань Acualine, отталкивает воду и пятна, ровно 190 см (продавец-партнёр площадки)",[
   ("Бежевый","cabecero-tapizado-capri-acualine-190x120x12-cm-moonia",349.00,"5194/5194938/large/0/68350333.webp")]),
]

# Готовые кровати 180 × 200 с подъёмом и изголовьем из обычной ткани (не букле), не шире 190 см (Alex, 14.12: добавить отдельной вкладкой)
READY = [
 ("saraneli","SARANELI",1880,2130,1030,"Ткань, стёганое изголовье, подъёмное основание",[
   ("Бежевый","saraneli-canape-abatible-180-x-200-cm-tela-beige-saraneli",319.99,"4521/4521230/large/0/65874971.webp"),
   ("Светло-серый","saraneli-canape-abatible-180-x-200-cm-tela-gris-claro-saraneli",319.99,"4521/4521229/large/0/68309795.webp"),
   ("Тауп","saraneli-canape-abatible-180-x-200-cm-tela-topo-saraneli",319.99,"4914/4914115/large/0/68573667.webp")]),
 ("nayola","NAYOLA",1890,2210,1020,"Вельвет, подъёмное основание",[
   ("Бежевый","nayola-canape-abatible-180-x-200-cm-pana-beige-nayola",379.99,"4170/4170993/large/0/65873110.webp"),
   ("Серый","nayola-canape-abatible-180-x-200-cm-pana-gris-nayola",379.99,"4170/4170990/large/0/59392175.webp"),
   ("Хвойно-зелёный","nayola-canape-abatible-180-x-200-cm-pana-verde-pino-nayola",379.99,"4914/4914118/large/0/68191836.webp")]),
 ("ribiola","RIBIOLA",1880,2130,1100,"Фактурная ткань, высокое изголовье 110 см, подъёмное основание",[
   ("Бежевый","ribiola-canape-abatible-180-x-200-cm-tela-texturizada-beige-ribiola",329.99,"4794/4794096/large/0/61746021.webp"),
   ("Антрацит","ribiola-canape-abatible-180-x-200-cm-tela-texturizada-gris-antracita-ribiola",329.99,"4794/4794169/large/0/69097284.webp")]),
 ("pacuro","PACURO с подсветкой",1880,2140,1000,"Фактурная ткань, LED-подсветка, подъёмное основание, короб 180 × 200 × 30 см",[
   ("Тауп","pacuro-canape-abatible-180-x-200-cm-con-leds-tela-texturizada-topo-pacuro",329.99,"5062/5062654/large/0/70193910.webp")]),
 ("justani","JUSTANI",1900,2130,1060,"Фактурная ткань, подъёмное основание, ровно 190 см",[
   ("Кремовый","justani-canape-abatible-de-180-x-200-cm-tela-texturizada-crema-justani",569.99,"3052/3052294/large/0/66568729.webp"),
   ("Серый","justani-canape-abatible-de-180-x-200-cm-tela-texturizada-gris-justani",569.99,"3797/3797410/large/0/66568805.webp")]),
]

def card(cat, maker, id_, name, W, H, mat, tags, vs, dims):
    vars_ = [{"n": n, "photo": C+img, "price": pr, "old": None, "url": V+slug} for n, slug, pr, img in vs]
    v0 = vars_[0]
    out = {"id": cat+":"+id_, "maker": maker, "name": name, "photo": v0["photo"], "price": v0["price"], "old": None,
           "usd": False, "pfrom": False, "url": v0["url"], "dims": dims, "W": W, "H": H, "tags": tags, "check": False, "mat": mat}
    if len(vars_) > 1: out["vars"] = vars_
    return out

def head_tags(tag, vs):
    if tag: return [tag]
    t = []
    if any("букле" in v[0].lower() for v in vs): t.append(BOU)
    if any("ткань" in v[0].lower() for v in vs): t.append(FAB)
    return t

base = [card("mbase", "Основание с подъёмом · Vente-unique", i, n, W, H, mat, ["Подъёмный механизм", "Матрас 180 × 200"], vs,
             f"{cm(W)} × {cm(L)} × {cm(H)} см, Ш × Д × В") for i, n, W, L, H, mat, vs in BASES]
head = [card("mhead", "Изголовье · Vente-unique", i, n, W, H, mat, head_tags(tag, vs), vs, f"{cm(W)} × {cm(H)} см, Ш × В")
        for i, n, tag, W, H, mat, vs in HEADS]
ready = [card("mready", "Готовая кровать · Vente-unique", i, n, W, H, mat, ["Подъёмный механизм", "Ткань", "Матрас 180 × 200"], vs,
              f"{cm(W)} × {cm(L)} × {cm(H)} см, Ш × Д × В") for i, n, W, L, H, mat, vs in READY]
assert all(x["W"] <= 1900 for x in base + head + ready)
if sys.argv[1:] == ["js"]:
    print("var MBASE=" + json.dumps(base, ensure_ascii=False) + ";")
    print("var MHEAD=" + json.dumps(head, ensure_ascii=False) + ";")
    print("var MREADY=" + json.dumps(ready, ensure_ascii=False) + ";")
else:
    print(len(base), len(head), sum(len(x.get("vars") or [1]) for x in base + head))
