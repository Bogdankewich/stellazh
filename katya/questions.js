// Вопросы для Кати. Новые вопросы добавляются в начало списка.
// id не меняем: по нему в таблице лежат ответы.
// pick: варианты на выбор (один). img: картинки для контекста. links: ссылки.
// closed: "текст" — вопрос закрыт с нашей стороны (уходит в «Закрытые»).
// notes: [{t:"дата", text:"..."}] — наши пояснения/ответы в ленте вопроса.
var PD="https://www.papelesdecorativos.com/";
function pd(path,ids){var slug=path.split("/").pop().replace(/^\d+-/,"").replace(/\.html$/,"");return{url:PD+path,img:ids.map(function(i){return PD+i+"-thickbox_default/"+slug+".jpg"})}}
function opt(id,label,o){o=o||{};o.id=id;o.label=label;return o}
function wp(id,path,ids,label,sub){var p=pd(path,ids);return opt(id,label,{img:p.img[0],url:p.url,sub:sub})}

function arte(id,f){return "https://edge.arte-international.com/media/"+id+"/conversions/"+f+"_Packshot_Web_LR-medium-two-thirds.jpg"}

var QUESTIONS=[
 {id:"q13-shoe-boots",added:"2026-12-16",room:"Коридор",urgent:1,
  title:"Обувницы: как уместить сапоги и две обувницы",
  text:"15.12 вечером выяснилось, что s2 не подходит: отсек для сапог 24 см в глубину (внутри ≈22), а Галине нужно 25 см (размер 38–39). Одной обувницы ей мало, хочет две: одну с отсеком для сапог, вторую просто с откидными ящиками. В стену 1600 две по 110 см не входят. Она нашла другую модель 110 × 24 × 118,5 с отсеком 28,5 см в ширину: сапоги встанут боком, верхняя полка ей нравится. Ещё спрашивала, не поставить ли обувницы на стену 1031 мм со стороны гостиной, где был закрытый шкаф для обуви (нужно переносить розетки) и что тогда будет справа от ТВ (ты ответила: консоль поменьше). Tribesigns на 6 полок ей не понравился (дверцы, ножки), он 35 см в глубину, проход остаётся 95 см. Как решаем?",
  pick:[
   opt("boot110-narrow","110 с отсеком для сапог + откидная 50 × 24 × 95 (Hauss Spole)",{img:"https://cdn1.vente-unique.com/thumbnails/product/5166/5166975/large/0/67996864.webp",url:"https://www.vente-unique.com/p/meuble-a-chaussures-avec-tiroir-et-2-abattants-blanc-50-24-95-cm",sub:"160,10 € + 99,99 €, ровно 160 см, глубина у обеих 24. Минус: у узкой деревянная столешница и ручки-кнопки, ножек нет"}),
   opt("boot90","Одна 90 × 24 × 127,5 с дверцей для сапог (Profibestshop)",{img:"https://cdn1.vente-unique.com/thumbnails/product/5311/5311395/large/0/71181504.webp",url:"https://www.vente-unique.com/p/meuble-a-chaussures-avec-3-abattants-1-tiroir-et-1-porte-mdf-90-x-24-x-127-5-cm-blanc",sub:"86,99 €, 3 откидных + ящик + высокий отсек, золотое основание. Отсек на глаз ≈22 см, ширину внутри не указали: сапоги 25 см могут не встать. Остаётся 70 см"}),
   opt("two-walls","Разнести: одна на стене 1600, вторая на стене 1031 мм у гостиной",{img:"img/hall-entry-1031.jpg",sub:"Перенос розеток"}),
   opt("one","Только одна 110 с отсеком для сапог + пуф/вешалка"),
   opt("other","Другое (в комментарии)")
  ],
  img:[{src:"img/hall-wall-1600.jpg",cap:"Стена под обувницы: максимум 1600 мм"},{src:"img/tribesigns-1512.jpg",cap:"Tribesigns, 6 полок: Галине не понравились дверцы и ножки"}],
  links:[{t:"Обувница 110 × 24 × 118,5, 3 откидных + дверь (прислала Галина)",u:"https://www.vente-unique.com/p/meuble-a-chaussures-etroit-meuble-avec-3-abattants-et-1-porte-rangement-chaussures-en-bois-pour-entree-110x24x118-5-cm-blanc"},
   {t:"Обувница 134 × 24 × 78 (предлагала ты)",u:"https://www.vente-unique.com/p/meuble-chaussures-134x24x78cm-3-compartiments-abattants-et-2-tiroirs-etagere-pour-l-entree-mdf-et-metal-blanc"},
   {t:"Tribesigns, 6 полок",u:"https://www.vente-unique.com/p/tribesigns-armoire-a-chaussures-meuble-de-rangement-pour-chaussures-a-6-niveaux-avec-etageres-reglables-meuble-a-chaussures-en-bois-autoportante-pour-lentree-le-couloir-le-salon-blanc"}]},

 {id:"q01-hall-ceiling",added:"2026-12-15",room:"Коридор",urgent:1,
  title:"Потолок в коридоре: бордо или белый?",
  text:"Стены коридора делаем бордо, на торце обои как в гостиной (Montagna), это решено 14.12. Остаётся потолок: Галина хочет бордовый, ты предлагала оставить белый. Нужно финальное решение, чтобы Иван считал краску.",
  pick:[
   opt("white","Белый потолок",{sub:"Коридор не «сжимается», бордо остаётся на стенах"}),
   opt("burgundy","Бордо и на потолке",{sub:"Как хочет Галина, эффект «коробки»"}),
   opt("other","Другое (напишу в комментарии)")
  ],
  img:[{src:"img/hall-render-1412.jpg",cap:"Твоя картинка от 14.12, которую Галина утвердила: торец в обоях, коридор бордо"},{src:PD+"280069-thickbox_default/papel-pintado-caselio-cocoon-uni-ccon107998126.jpg",cap:"Ориентир цвета бордо: Caselio Cocoon Uni, гранат"}],
  links:[{t:"Страница обоев: коридор",u:"https://bogdankewich.github.io/stellazh/oboi/#hall"}]},

 {id:"q02-older-wallpaper",added:"2026-12-15",room:"Детская старшей",urgent:1,
  title:"Обои старшей: какой вариант заказываем?",
  text:"Две стены в углу у изголовья. Нейтрально: беж или беж с розовым. Чтобы Иван поклеил до Нового года, нужен вариант с отправкой за 4–7 рабочих дней (Misaki и Pictura идут около 15 дней, к НГ не успеют). Сколько рулонов — тоже напиши, если знаешь размеры стен.",
  pick:[
   wp("natte-beige","natte/35153-papel-pintado-caselio-natte-uni-nae101561358.html",[100640],"Natté Uni, беж","Caselio · 44,85 € · 7 раб. дней"),
   wp("linen-ed2","papel-pintado-vinilico-liso-con-textura/81171-papel-pintado-caselio-linen-edition-2-metallise-lni103231023.html",[240461],"Linen Edition 2, беж с золотом","Caselio · 44,85 € · 7 раб. дней"),
   wp("natte-rose","natte/35120-papel-pintado-caselio-natte-uni-metallise-nae101574022.html",[100588],"Natté Métallisé, розовый с золотом","Caselio · 44,85 € · 7 раб. дней"),
   wp("trendy","papel-pintado-vinilico-liso-con-textura/85307-papel-pintado-saint-honore-trendy-touch-1610-6817.html",[251047],"Trendy Touch 1610-6817, розовый","Saint Honoré · 38,72 € · ≈4 раб. дня"),
   wp("linen2-4407","linen-2/62761-papel-pintado-caselio-linen-2-uni-linn68524407.html",[180867],"Linen 2 Uni, розовый 4407","Caselio · 44,85 € · 7 раб. дней"),
   wp("linen2-4622","linen-2/62762-papel-pintado-caselio-linen-2-uni-linn68524622.html",[180868],"Linen 2 Uni, розовый 4622","Caselio · 7 раб. дней")
  ],
  links:[{t:"Страница обоев: детская старшей",u:"https://bogdankewich.github.io/stellazh/oboi/#older"}]},

 {id:"q03-younger-wallpaper",added:"2026-12-15",room:"Детская младшей",
  title:"Обои младшей: с рисунком или однотонные?",
  text:"Галине из цветных понравились Casadeco Once Upon a Time (ромбы) и Decoas Alice (гуси). Однотонные из списка старшей ей нравятся все.",
  pick:[
   wp("once","papel-pintado-infantil-y-bebes/94427-papel-pintado-infantil-casadeco-once-upon-a-time-3-carnival-day-outt202944286.html",[280417],"Once Upon a Time, ромбы","Casadeco · 44,62 € · 7 раб. дней"),
   wp("alice","papel-pintado-infantil-y-bebes/94672-papel-pintado-infantil-decoas-alice-goose-garden-027-ali.html",[281431],"Alice, гуси","Decoas · 51,91 € · 9 раб. дней"),
   opt("plain","Однотонные (как у старшей)",{sub:"Какие именно — в комментарии"})
  ],
  links:[{t:"Страница обоев: детская младшей",u:"https://bogdankewich.github.io/stellazh/oboi/#younger"}]},

 {id:"q04-master-wallpaper",added:"2026-12-15",room:"Мастер-спальня",
  title:"Мастер-спальня: обои и персиковый",
  text:"Altagamma Woven Галине показалась дорогой (≈3 рулона) и «бесцветной». Ещё она боится, что детские и мастер выходят одинаковые (розовое, персиковое), и думает отказаться от персикового в мастер. Что предлагаешь?",
  pick:[
   wp("altagamma","altagamma-woven/82907-papel-pintado-sirpi-altagamma-woven-26140.html",[244892],"Altagamma Woven 26140","Sirpi · 95,59 € · ≈15 раб. дней"),
   wp("pigmentum","papel-pintado-vinilico-liso-con-textura/78950-papel-pintado-cristiana-masi-pictura-pigmentum-39076.html",[233100],"Pictura Pigmentum 39076, зелёный","Cristiana Masi · 63,66 €"),
   wp("lelin","le-lin-3/76235-papel-pintado-para-casamance-le-lin-3-f73818854.html",[224608],"Le Lin 3, коричневый лён","Casamance · 107,67 € · 7 раб. дней"),
   opt("search","Ищем другие (что именно — в комментарии)")
  ],
  links:[{t:"Страница обоев: мастер",u:"https://bogdankewich.github.io/stellazh/oboi/#master"}]},

 {id:"q05-sconces",added:"2026-12-15",room:"Свет",
  title:"Бра, которые Галина всё-таки покупает: куда их?",
  text:"11.12 ты советовала эти два бра не брать. 15.12 Галина пишет, что купит всё, «а там придумаем, куда ставить». Отговариваем ещё раз или подбираем место?",
  pick:[
   opt("dissuade","Отговорить ещё раз",{sub:"Предложить замену (какую — в комментарии)"}),
   opt("place","Оставить, вот куда ставим",{sub:"Место — в комментарии"})
  ],
  img:[
   {src:"https://cdn1.vente-unique.com/thumbnails/product/4618/4618305/medium/0/61811862.jpg",cap:"Бра PILIA, 2 спота, золото, 35,99 €",u:"https://www.vente-unique.com/p/applique-2-lampes-pilia-metal-dore-et-verre-atmosphera"},
   {src:"https://cdn1.vente-unique.com/thumbnails/product/4044/4044659/medium/0/47953480.jpg",cap:"Бра LED, золото, акрил, 30,89 €",u:"https://www.vente-unique.com/p/applique-murale-interieur-led-or-lampe-murale-moderne-16-w-luminaire-murale-en-acrylique-pour-chambre-salon-hotel-escalier-blanc-chaud-3000-k"}
  ]},

 {id:"q06-makeup-chair",added:"2026-12-15",room:"Мебель",
  title:"Розовый вращающийся стул для макияжа: подходит и куда?",
  text:"Галина прислала его 15.12 без комментария. Нужно понять, в какую комнату и подходит ли по стилю.",
  pick:[
   opt("master","Мастер-спальня"),
   opt("older","Детская старшей"),
   opt("no","Не брать / другой (в комментарии)")
  ],
  img:[{src:"https://cdn1.vente-unique.com/thumbnails/product/5318/5318823/medium/0/71266568.jpg",cap:"Стул для макияжа, вращающийся, на колёсах, 79,99 €",u:"https://www.vente-unique.com/p/chaise-maquillage-pivotante-sans-accoudoirs-support-dorsal-roulettes-regl-ht-rose-molleton"}]},

 {id:"q07-living-rug",added:"2026-12-15",room:"Гостиная",
  title:"Ковёр 3×4 в гостиной и выступ камина",
  text:"Галина уже заказала бежевый ковёр 3×4 м и жалеет, что он закроет весь пол. Спрашивает, влезет ли он с выступом камина. Оставляем или меняем на меньший?",
  pick:[
   opt("keep","Оставляем 3×4, влезает"),
   opt("smaller","Меняем на меньший (размер — в комментарии)")
  ]},

 {id:"q08-older-leroy",added:"2026-12-15",room:"Детская старшей",
  title:"Кровать-банкетка и стеллажи Леруа для старшей: заказываем?",
  text:"11.12 ты написала, что с кроватью Леруа всё будет ок. Осталось подтвердить состав для заказа Иваном: кровать-банкетка 140×200 с выдвижным местом (выдвигать на 85 см) в бежевом бархате: Галина 10.12 нашла бежевую версию, Réf 79030840, 337,99 €, и стеллажи 59×29×180 с дверцами: 2 у старшей, 1 у младшей вдоль кровати?",
  img:[{src:"img/leroy-bed-beige.jpg",cap:"Бежевая версия, скрин Галины 10.12"}],
  pick:[
   opt("yes","Да, как описано"),
   opt("changes","Да, но с изменениями (в комментарии)"),
   opt("no","Нет, ищем другое")
  ],
  links:[
   {t:"Кровать-банкетка, розовая версия (бежевая — Réf 79030840)",u:"https://www.leroymerlin.fr/produits/lit-banquette-angle-140-x-200-cm-avec-lit-gigogne-sommier-a-lattes-et-dossier-petales-en-velours-rose-79116779.html"},
   {t:"Стеллаж 59×29×180 с дверцами, Leroy Merlin",u:"https://www.leroymerlin.fr/produits/bibliotheque-blanche-59-x-29-x-180-cm-avec-portes-systeme-anti-basculement-ideale-pour-salon-chambre-ou-cuisine-72334406.html"}
  ]},
 {id:"q09-arte-shade",added:"2026-12-15",room:"Гостиная",urgent:1,
  title:"Обои гостиной Arte Montagna: подтверди оттенок и количество",
  text:"Обои одни на зону стола, стену за роялем и торец коридора. Твой фаворит Pearl 63520A, Галина цвет доверяет тебе. Перед заказом в Испании нужно финально подтвердить оттенок и число рулонов (рулон 10,05 × 0,70 м = 7 м²).",
  pick:[
   opt("pearl","Pearl 63520A",{img:arte("bffe29b8-92a7-423c-9fbb-3739963210f6","Merino_Montagna_63520"),sub:"Основной вариант"}),
   opt("alabaster","Alabaster 63521A",{img:arte("bf8a8acc-9448-4d28-8919-4f3d5c31ec0b","Merino_Montagna_63521")}),
   opt("beige","Beige 63522A",{img:arte("82bf6af5-ea2d-43f1-95bc-3a75ef5de780","Merino_Montagna_63522")})
  ],
  links:[{t:"Arte Montagna 63520A",u:"https://www.arte-international.com/es/colecciones/textura-ignis/montagna-1/63520A"},{t:"Страница обоев: гостиная",u:"https://bogdankewich.github.io/stellazh/oboi/#living"}]},

 {id:"q10-hall-rest",added:"2026-12-15",room:"Коридор",closed:"Неактуально: 15.12 вечером Галина отказалась от одной s2 (не входят сапоги) и хочет две обувницы. Новый вопрос: «Обувницы: как уместить сапоги и две обувницы».",
  title:"Коридор: что рядом с обувницей и нужен ли шкаф на «основе»",
  text:"Галина выбрала одну обувницу s2 (110 × 24 × 120, белая, рифлёный фасад, золотые ножки), стена 160 см, остаётся около 50 см. 14.12 она ещё прислала белую обувницу с ящиками как «основу, сделать мне шкаф для обуви». И ты спрашивала, ставим ли туда пуф и вешалку. Что делаем?",
  img:[{src:"https://cdn1.vente-unique.com/thumbnails/product/5208/5208694/large/0/68579338.webp",cap:"Выбранная обувница s2, 110 см",u:"https://www.vente-unique.com/p/meuble-a-chaussures-110-x-24-x-120-cm-blanc-avec-facade-striee-et-pieds-dores-1-tiroir-2-abattants-et-1-porte-laterale"},{src:"img/shoe-base-1412.jpg",cap:"«Основа для шкафа», скрин Галины 14.12"}],
  pick:[
   opt("pouf","s2 + пуф/банкетка в остаток"),
   opt("hanger","s2 + вешалка"),
   opt("both","s2 + пуф и вешалка"),
   opt("cabinet","Делаем шкаф на «основе» (подробно в комментарии)")
  ]},

 {id:"q11-older-rug",added:"2026-12-15",room:"Детская старшей",
  title:"Розовый коврик у старшей: меняем на бежевый?",
  text:"Розовый коврик уже заказан (tapis.fr, Calissa). Решили, что у старшей бежевая кровать и розовые обои, Галина готова поменять коврик на бежевый. Меняем?",
  pick:[
   opt("keep","Оставляем розовый"),
   opt("beige","Меняем на бежевый"),
   opt("none","Без коврика")
  ],
  links:[{t:"Коврик Calissa, tapis.fr",u:"https://www.tapis.fr/tapis-calissa-85435"}]},

 {id:"q12-kassi-shelf",added:"2026-12-15",room:"Детская старшей",
  title:"Полка Kassi над столом старшей: вернуть в заказ?",
  text:"Галина убрала её из корзины Vente-unique («полочки удалила пока»), но готова вернуть, если тебе нравится. Заказ она собирает сейчас, ответ нужен быстро.",
  pick:[
   opt("yes","Вернуть"),
   opt("no","Не нужна"),
   opt("other","Другая полка (ссылка в комментарии)")
  ],
  img:[{src:"https://cdn1.vente-unique.com/thumbnails/product/5184/5184386/medium/0/71227057.jpg",cap:"KASSI, 119 см, белая"}],
  links:[{t:"Полка KASSI, 3 уровня, 119 см, белая, 35,99 €",u:"https://www.vente-unique.com/p/etagere-a-trois-niveaux-119-cm-blanc-kassi"}]}
];
