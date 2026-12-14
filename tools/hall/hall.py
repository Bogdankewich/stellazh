# Источник данных вкладок «Зеркало» и «Обувница» (прихожая): python3 tools/hall/hall.py js -> строки var MIRRORS=…; var SHOES=… для index.html.
# Всё с vente-unique.es (одна позиция — с vente-unique.com, во Франции). Фото — прямо с CDN магазина.
import json, sys
V = "https://www.vente-unique.es/p/"
C = "https://cdn1.vente-unique.com/thumbnails/product/"

# Зеркала: ориентир KARE Ombra (чёрный металл 80×200), Cleo (тонкая рама из дуба 70×200), Opera (латунь, скруглённый верх 80×190).
# Нужно 70–80 × 190–200, не больше 80 × 200, только настенные (на опоре-ноге не подходят), без классических рам-багетов. Точно в размер на сайте только MYRA и ELVIRE, дальше — самые близкие по стилю 170–185 см.
FIT, NEAR, LOW = "Точно в размер", "Чуть ниже: 175–185 см", "Ниже: 170 см"
M = [
 ("m1","MYRA, тонкая чёрная алюминиевая рама","myra-gran-espejo-rectangular-de-aluminio-an-70-x-alt-200-cm-negro-myra",149.99,None,70,3,200,[FIT,"Чёрный металл","Как Ombra"],"Алюминий, чёрный, прямоугольное","4219/4219267/large/0/69020099.webp"),
 ("m4","Тонкая алюминиевая рама, 177 × 77","espejo-de-pie-curvo-177-x-77-cm-marco-de-aleacion-de-aluminio-vidrio-templado-tamano-grande-negro",184.90,None,77,2,177,[NEAR,"Чёрный металл","Золото / латунь","Вешается на стену"],"Алюминиевый сплав, закалённое стекло, сзади крючки, складная опора (продавец-партнёр площадки)","4815/4815083/large/0/59624269.webp"),
 ("m5","ISIDORE, «окно» в чёрной металлической раме","isidore-espejo-ventana-de-metal-an-80-x-alt-180-cm-isidore",179.99,None,80,3,180,[NEAR,"Чёрный металл","С переплётом"],"Металл 2 мм, чёрный, зеркало с переплётом-окном","4865/4865750/large/0/71357165.webp"),
 ("m6","SAULLCET, чёрная деревянная рама","espejo-saullcet-negro",319.99,None,75,4,175,[NEAR,"Чёрный"],"Павловния, чёрная краска, прямоугольное (Beliani)","3707/3707987/large/0/66928770.webp"),
 ("m7","EZAREL, арка","ezarel-gran-espejo-arco-de-madera-de-paulownia-an-80-x-alt-180-cm-negro-ezarel",139.99,None,80,2.9,180,[NEAR,"Арка","2 цвета"],"Павловния, матовый, верх аркой","4218/4218053/large/0/69037781.webp"),
 ("m10","Золотистая тонкая рама, 180 × 80","espejo-de-pie-marco-de-metal-180-x-80-cm-rectangular-para-salon-o-vestidor-dorado",179.70,None,80,None,180,[NEAR,"Золото / латунь","Напольное или на стену"],"Металл, золото, прямоугольное (продавец-партнёр площадки)","4786/4786493/large/0/58441583.webp"),
 ("m11","Золотистая тонкая рама, 177 × 77","espejo-de-pie-rectangular-177x77-cm-con-marco-dorado-diseno-minimalista-y-moderno",164.01,210.08,77,1.5,177,[NEAR,"Золото / латунь","Напольное или на стену"],"Рама пластик под золото, минималистичная (продавец-партнёр площадки)","4817/4817610/large/0/59798743.webp"),
 ("m13","BIOLLET, светлое дерево","espejo-180-madera-clara-biollet",299.99,None,80,3,180,[NEAR,"Дерево","Как Cleo"],"Павловния, светлое дерево (Beliani)","3172/3172346/large/0/66928897.webp"),
 ("m15","HARVIL, органичная форма, сосна","harvil-gran-espejo-mural-organico-de-madera-de-pino-l-68-x-a-178-cm-natural-harvil",169.99,None,68,2.5,178,[NEAR,"Дерево","Мягкая форма"],"Сосна, натуральный, мягкий контур. Уже на 2 см","3704/3704265/large/0/56080004.webp"),
 ("m16","Чёрная рама с LED-подсветкой","espejo-de-pie-o-de-pared-rectangular-de-70-x-170-cm-con-led-modelo-neva-negro",209.00,None,70,4,170,[LOW,"Чёрный металл","Подсветка"],"Металл, чёрный, LED с тремя оттенками света (Petits-Meubles)","5233/5233498/large/0/68975722.webp"),
 ("m17","SELUR, тонкая чёрная рама","espejo-de-pared-con-marco-negro-170x65cm-diseno-moderno-selur",158.98,None,65,None,170,[LOW,"Чёрный"],"Тонкая чёрная рама (продавец-партнёр площадки)","4837/4837547/large/0/60599264.webp"),
 ("m18","SHANGI, арка, чёрный","gran-espejo-arqueado-de-madera-de-paulownia-l-65-x-a-170-cm-negro-shangi",109.99,None,65,None,170,[LOW,"Арка","Чёрный"],"Павловния, чёрный, верх аркой","2747/2747213/large/0/69037772.webp"),
 ("m19","MOKAI, органичная форма, орех","mokai-gran-espejo-organico-de-madera-de-hevea-an-70-x-alt-170-cm-color-nogal-mokai",189.99,199.99,70,4,170,[LOW,"Дерево","Мягкая форма"],"Массив гевеи цвета ореха, скруглённый контур","4865/4865761/large/0/70664250.webp"),
 ("m20","Золотистая алюминиевая рама, 180 × 80","espejo-de-pie-de-180-x-80-cm-marco-de-aluminio-dorado-espejo-de-pared-moderno-para-colocar-de-pie-o-colgar",214.96,None,80,None,180,[NEAR,"Золото / латунь","Напольное или на стену"],"Алюминий, золото (продавец-партнёр площадки)","4730/4730177/large/0/56562771.webp"),
 ("m22","Тонкая чёрная рама, 165 × 60","espejo-de-cuerpo-entero-con-marco-fino-negro-165-x-60-cm-espejo-grande-de-pie-para-dormitorio-vestidor-y-espejo-de-pared",251.04,None,60,None,165,["Ниже: 165 см","Чёрный металл"],"Тонкая чёрная рама, вешается на стену (продавец-партнёр площадки)","4053/4053313/large/0/68200316.webp"),
 ("m23","AYORI, органичная форма, светлая сосна","ayori-espejo-organico-de-madera-de-pino-an-60-x-alt-165-cm-natural-claro-ayori",109.99,119.99,60,3,165,["Ниже: 165 см","Дерево","Мягкая форма"],"Сосна и МДФ, светлый натуральный, вешается на стену","4865/4865765/large/0/70664262.webp"),
 ("m24","Чёрная алюминиевая рама, 165 × 60","espejo-rectangular-de-cuerpo-entero-165x60-cm-marco-de-aluminio-negro-montaje-en-pared-suelo",102.70,None,60,3,165,["Ниже: 165 см","Чёрный металл"],"Алюминий, чёрный, крепится на стену (продавец-партнёр площадки)","4923/4923169/large/0/63266462.webp"),
 ("m25","GANSU, волнистая металлическая рама, беж","gansu-gran-espejo-de-metal-ondulado-l-70-x-alt-160-cm-beige-gansu",129.99,None,70,2,160,["Ниже: 160 см","Мягкая форма","Светлое"],"Металл и МДФ, беж, волнистый край","2752/2752929/large/0/68414471.webp"),
 ("m26","SANYA, светлая гевея","sanya-gran-espejo-de-madera-de-hevea-an-60-x-alt-160-cm-natural-sanya",109.99,None,60,3,160,["Ниже: 160 см","Дерево","Как Cleo"],"Массив гевеи, натуральный, простая рама. Крепление на стену уточнить","4306/4306688/large/0/69020102.webp"),
 ("m27","RANJI, овал, рама с бороздками","ranji-espejo-ovalado-de-madera-de-paulownia-an-50-x-alt-165-cm-natural-oscuro-ranji",99.99,None,50,3,165,["Ниже: 165 см","Дерево","Мягкая форма"],"Павловния, тёмное дерево, концентрические бороздки, вешается на стену","4865/4865754/large/0/70740784.webp"),
]

# Обувницы: ориентир Maisons du Monde — узкие (19 см) закрытые с откидными секциями, ~100 × 95 см; низ открытый или высокие ножки.
LEGS, WALL, OPEN, ADD = "На ножках", "Навесная: пол под ней свободен", "Открытая ниша внизу", "Низ закрыт: нужны ножки"
S = [
 ("s1","Белая, 3 откидные секции, золотые ножки","zapatero-moderno-de-madera-con-3-puertas-abatibles-patas-de-metal-dorado-y-diseno-anticaidas-zapatero-grande-blanco-49-x-29-x-120-cm",109.41,119.52,49,29,120,[LEGS,"Узкая"],"Плита, белая. Ножки высокие: под ней проходит робот-пылесос","4575/4575589/large/0/65816172.webp",None),
 ("s2","Белая, рифлёный фасад, золотые ножки","https://www.vente-unique.com/p/meuble-a-chaussures-110-x-24-x-120-cm-blanc-avec-facade-striee-et-pieds-dores-1-tiroir-2-abattants-et-1-porte-laterale",160.20,229,110,24,120,[LEGS,"Узкая"],"ДСП и металл, белая. Под корпусом 12 см. 2 откидные секции, ящик, боковая дверца. Только на французском сайте","5208/5208694/large/0/68579338.webp","FR"),
 ("s3","Белая, 4 откидные секции, столешница под мрамор","zapatero-con-4-puertas-abatibles-y-tapa-efecto-marmol-mdf-105-x-24-x-95-5-cm-blanco",107.99,None,105,24,95.5,[LEGS,"Узкая","Как Maisons du Monde"],"МДФ, белая, верх под мрамор (Merax)","5311/5311504/large/0/71182564.webp",None),
 ("s4","Белая, рельефные фасады, 4 откидные секции","zapatero-105x24x90-cm-con-4-estantes-abatibles-paneles-texturados-3d-estante-superior-mdf-blanco",106.99,None,105,24,90,[ADD,"Узкая","Как Maisons du Monde"],"МДФ, белая, золотые ручки (ModernLuxe). По отзыву — крепить к стене","4918/4918480/large/0/63112836.webp",None),
 ("s5","Белая, 2 откидные секции, открытый ящик внизу","zapatero-blanco-de-80x24x102-cm-con-2-puertas-abatibles",115.99,None,80,24,102,[OPEN,"Узкая"],"ДСП и металл, белая фактурная (Hauss Spole). Внизу открытый ящик для ежедневной обуви","5036/5036970/large/0/66730185.webp",None),
 ("s6","VITTO, белая, 4 откидные секции и 3 ящика","zapatera-abatible-blanco-100x22x99-5-vitto",137.90,None,100,22,99.5,[ADD,"Узкая","Как Maisons du Monde"],"МДФ, белая (Vicco)","4778/4778997/large/0/64873346.webp",None),
 ("s7","HELGE, белая","armario-para-zapatos-blanco-108x23-5x107-5-helge",169.90,None,108,23.5,107.5,[ADD,"Узкая"],"ДСП и металл, белая (Vicco)","4778/4778966/large/0/64868199.webp",None),
 ("s8","MARZIALO, белая с золотом, навесная","marzialo-zapatero-con-4-compartimentos-abatibles-y-2-huecos-blanco-y-dorado-marzialo",189.99,None,125.1,26.8,85,[WALL,"Узкая"],"Глянцевый меламин, 4 откидные секции и 2 открытые ниши, открывание нажатием","4385/4385451/large/0/70659971.webp",None),
 ("s9","FRALYN, навесная","fralyn-zapatero-con-4-compartimentos-abatibles-blanco-y-dorado-fralyn-de-pascal-morabito",139.99,149.99,80,25,80,[WALL,"Узкая"],"МДФ и меламин, 4 откидные секции. Дизайн Pascal Morabito","4385/4385458/large/0/70659993.webp",None),
 ("s10","JALIDO, беж и светлое дерево, навесная","jalido-zapatero-con-2-compartimentos-abatibles-y-2-estantes-abiertos-beige-y-color-natural-claro-jalido",109.99,119.99,98.2,25,69.2,[WALL,"Узкая"],"Меламин, 2 откидные секции и 2 открытые полки","4982/4982535/large/0/69189806.webp",None),
 ("s11","LOTULA","lotula-mueble-zapatero-con-4-compartimentos-abatibles-blanco-y-natural-lotula",139.99,149.99,120.5,30,79.2,[ADD],"Меламин, 4 откидные секции","3954/3954441/large/0/70712413.webp",None),
 ("s13","Ротанг, светлое дерево, металлические ножки","zapatero-en-color-natural-con-4-puertas-de-ratan-tiradores-negros-y-patas-metalicas",155.99,None,121,25,91.5,[LEGS,"Узкая"],"Меламин, двери с ротангом, чёрные ручки (OKWISH)","4699/4699363/large/0/56063911.webp",None),
 ("s14","Белая, 2 двери и 2 ящика, золотые ножки","mueble-para-zapatos-moderno-140x39x84-cm-2-puertas-y-2-cajones-estantes-ajustables-patas-doradas-blanco",208.99,None,140,39,84,[LEGS],"ДСП, белая, регулируемые полки (ModernLuxe). Глубже остальных: 39 см","4625/4625909/large/0/55225927.webp",None),
 ("s15","VALONIRO, беж с золотом","valoniro-zapatero-con-2-puertas-y-1-cajon-beige-y-dorado-valoniro",169.99,179.99,80,35,80.8,[ADD],"МДФ и меламин, матовый лак, 2 двери и ящик","4994/4994650/large/0/70712504.webp",None),
 ("s16","JANAKIA, белая и светлое дерево","janakia-zapatero-con-1-puerta-y-3-compartimentos-abatibles-natural-y-blanco-janakia",179.99,209.99,102,30,130,[ADD],"Меламин, дверь и 3 откидные секции","4578/4578934/large/0/70659982.webp",None),
 ("s17","RIVAYA, беж и светлое дерево","rivaya-zapatero-con-3-compartimentos-abatibles-y-4-huecos-beige-y-natural-claro-rivaya",119.99,None,80,25,128.6,[ADD,"Узкая"],"Меламин, 3 откидные секции и открытые ниши","4898/4898781/large/0/68074413.webp",None),
 ("s18","NALYRA, без ручек","nalyra-zapatero-con-3-puertas-y-3-compartimentos-blanco-nalyra",169.99,None,120,35,80,[ADD],"Меламин, 3 двери с нажимом, сбоку 3 открытые полки","4894/4894502/large/0/68191854.webp",None),
 ("s19","SKAIDO, белая и светлое дерево","mueble-zapatero-de-3-puertas-y-3-estantes-blanco-y-natural-claro-skaido",84.99,94.99,120,30,80,[ADD],"Меламин, 3 двери и 3 открытые ниши","1258/1258299/large/0/70659947.webp",None),
 ("s20","Белая, 4 двери, 2 ящика и открытые полки","zapatero-con-2-cajones-3-compartimentos-abiertos-y-4-puertas-batientes-110-x-26-x-100-cm-tablero-de-particulas-blanco",143.99,None,110,26,100,[ADD,"Узкая"],"ДСП, белая (Merax)","4038/4038267/large/0/47866424.webp",None),
 ("s21","Белая, 4 откидные секции, 2 ящика, открытые полки","zapatero-blanco-con-4-puertas-basculante-y-2-cajones-para-entrada-y-pasillo",189.99,None,110,26,100,[ADD,"Узкая"],"Меламин, белая (OKWISH)","4429/4429549/large/0/52475782.webp",None),
]

CHECK = {"s1"}  # у s1 в заголовке 49 × 29 × 120, в характеристиках 80 × 24 × 118,5
# Цвета одного изделия — на одной карточке (item.vars, первый = основной). (n, slug, price, old, W, D, H, img, mat)
COL = {
 "m7": ("Чёрный", [("Белый","ezarel-gran-espejo-arco-en-madera-de-paulownia-an-80-x-alt-180-cm-blanco-ezarel",139.99,None,80,2.9,180,"4218/4218054/large/0/69037783.webp","Павловния, матовый белый, верх аркой")]),
 "m4": ("Чёрный", [("Золото","espejo-de-pie-177-x-77-cm-espejo-autoportante-se-puede-colgar-o-apoyar-en-la-pared-espejo-de-pie-grande-dorado",173.60,None,77,None,177,"4815/4815080/large/0/59624229.webp","Алюминиевый сплав, золото, сзади крючки, складная опора (продавец-партнёр площадки)")]),
 "s11": ("Белый и дерево", [("Беж и травертин","lotula-mueble-zapatero-con-4-compartimentos-abatibles-beige-y-efecto-travertino-lotula",129.99,149.99,120.5,30,79.2,"4868/4868190/large/0/70659970.webp","Меламин, беж и фасады под травертин, 4 откидные секции")]),
 "s9": ("Белый с золотом", [("Беж с золотом","fralyn-zapatero-con-4-compartimentos-abatibles-beige-y-dorado-fralyn-de-pascal-morabito",149.99,None,80,25,80,"3800/3800049/large/0/70659958.webp",None)]),
 "s18": ("Белый", [("Беж","nalyra-zapatero-con-3-puertas-y-3-compartimentos-beige-nalyra",149.99,169.99,120,35,80,"4894/4894503/large/0/68191852.webp",None)]),
}
def dimstr(W, D, H): return " × ".join(cm(x) for x in (W, D, H) if x is not None) + (" см, Ш × Г × В" if D is not None else " см, Ш × В")
def cm(v): return f"{v:g}".replace(".", ",")
def rows(src, cat, maker, extra=None):
    out = []
    for r in src:
        id_, name, slug, price, old, W, D, H, tags, mat, img = r[:11]
        site = r[11] if len(r) > 11 else None
        url = slug if slug.startswith("https://") else V + slug
        dims = dimstr(W, D, H)
        it = {"id": cat+":"+id_, "maker": maker + (" · vente-unique.com (Франция)" if site == "FR" else ""), "name": name,
                    "photo": C+img, "price": price, "old": old, "usd": False, "pfrom": False, "url": url, "dims": dims,
                    "W": round(W*10), "H": round(H*10), "tags": tags, "check": id_ in CHECK, "mat": mat}
        if id_ in COL:
            base, extra = COL[id_]
            it["vars"] = [{"n": base, "photo": it["photo"], "price": price, "old": old, "url": url, "mat": mat, "dims": dims}] + \
                [{"n": n, "photo": C+im, "price": pr, "old": ol, "url": V+sl, "mat": mt or mat, "dims": dimstr(w, d, h)} for n, sl, pr, ol, w, d, h, im, mt in extra]
            it["tags"] = it["tags"] + ([] if "2 цвета" in it["tags"] else [f"{len(it['vars'])} цвета"])
        out.append(it)
    return out
mir = rows(M, "mir", "Зеркало · Vente-unique")
sho = rows(S, "shoe", "Обувница · Vente-unique")
if sys.argv[1:] == ["js"]:
    print("var MIRRORS=" + json.dumps(mir, ensure_ascii=False) + ";")
    print("var SHOES=" + json.dumps(sho, ensure_ascii=False) + ";")
else:
    print(len(mir), len(sho))
