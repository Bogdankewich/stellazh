// Вопросы для Кати. Новые вопросы добавляются в начало списка.
// id не меняем: по нему в таблице лежат ответы.
// pick: варианты на выбор (один). img: картинки для контекста. links: ссылки.
// closed: "текст" — вопрос закрыт с нашей стороны (уходит в «Закрытые»).
// notes: [{t:"дата", text:"..."}] — наши пояснения/ответы в ленте вопроса.
var PD="https://www.papelesdecorativos.com/";
function pd(path,ids){var slug=path.split("/").pop().replace(/^\d+-/,"").replace(/\.html$/,"");return{url:PD+path,img:ids.map(function(i){return PD+i+"-thickbox_default/"+slug+".jpg"})}}
function opt(id,label,o){o=o||{};o.id=id;o.label=label;return o}
function wp(id,path,ids,label,sub){var p=pd(path,ids);return opt(id,label,{img:p.img[0],url:p.url,sub:sub})}

var QUESTIONS=[
 {id:"q01-hall-ceiling",added:"2026-12-15",room:"Коридор",urgent:1,
  title:"Потолок в коридоре: бордо или белый?",
  text:"Стены коридора делаем бордо, на торце обои как в гостиной (Montagna), это решено 14.12. Остаётся потолок: Галина хочет бордовый, ты предлагала оставить белый. Нужно финальное решение, чтобы Иван считал краску.",
  pick:[
   opt("white","Белый потолок",{sub:"Коридор не «сжимается», бордо остаётся на стенах"}),
   opt("burgundy","Бордо и на потолке",{sub:"Как хочет Галина, эффект «коробки»"}),
   opt("other","Другое (напишу в комментарии)")
  ],
  img:[{src:PD+"280069-thickbox_default/papel-pintado-caselio-cocoon-uni-ccon107998126.jpg",cap:"Ориентир цвета бордо: Caselio Cocoon Uni, гранат"}],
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
  text:"11.12 ты написала, что с кроватью Леруа всё будет ок. Осталось подтвердить состав для заказа Иваном: кровать-банкетка 140×200 (с выдвижным местом, выдвигать на 85 см), цвет бежевый, если он есть у этой модели, и стеллажи 59×29×180 с дверцами: 2 у старшей, 1 у младшей вдоль кровати?",
  pick:[
   opt("yes","Да, как описано"),
   opt("changes","Да, но с изменениями (в комментарии)"),
   opt("no","Нет, ищем другое")
  ],
  links:[
   {t:"Кровать-банкетка 140×200, Leroy Merlin",u:"https://www.leroymerlin.fr/produits/lit-banquette-angle-140-x-200-cm-avec-lit-gigogne-sommier-a-lattes-et-dossier-petales-en-velours-rose-79116779.html"},
   {t:"Стеллаж 59×29×180 с дверцами, Leroy Merlin",u:"https://www.leroymerlin.fr/produits/bibliotheque-blanche-59-x-29-x-180-cm-avec-portes-systeme-anti-basculement-ideale-pour-salon-chambre-ou-cuisine-72334406.html"}
  ]}
];
