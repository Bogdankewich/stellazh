// Голосование клиента (стеллаж, шторы, обои). Ответы пишутся в эту таблицу.
// Пароль сводки хранится в свойствах скрипта (Project Settings → Script Properties → PASSWORD),
// чтобы его не было в репозитории.
var PASSWORD = PropertiesService.getScriptProperties().getProperty('PASSWORD') || '';
var SHEET = 'Ответы';
var LABEL = {y:'Нравится', m:'Возможно', n:'Не подходит'};
var COLS = 7; // Время | Голосующий | Ключ | ID | Вариант | Ответ | Категория
// Категория по префиксу id: без префикса — стеллаж (старые id не менялись).
var CATS = {curtain: 'Шторы', wallpaper: 'Обои', combo: 'Гостиная: сочетания', dining: 'Столовая: подбор', dinvar: 'Столовая: варианты', bed: 'Кровать', mbed: 'Кровать: мастер', mbase: 'Мастер: основание', mhead: 'Мастер: изголовье', mready: 'Мастер: готовые', mir: 'Зеркало', shoe: 'Обувница', bar: 'Барные стулья', final: 'Финальный выбор'};
function category_(id) {
  var m = String(id).match(/^([a-z]+):/);
  return m && CATS[m[1]] ? CATS[m[1]] : 'Стеллаж';
}

function doGet(e) {
  var url = 'https://bogdankewich.github.io/stellazh/' + (e && e.parameter && 'admin' in e.parameter ? '?admin' : '');
  return HtmlService.createHtmlOutput('<p>Страница переехала: <a href="' + url + '" target="_top">' + url + '</a></p>').setTitle('Выбор вариантов');
}

function sheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(SHEET) || ss.getSheets()[0];
  if (sh.getName() !== SHEET) sh.setName(SHEET);
  if (sh.getLastRow() === 0) sh.appendRow(['Время', 'Голосующий', 'Ключ', 'ID', 'Вариант', 'Ответ', 'Категория']);
  else if (!sh.getRange(1, 7).getValue()) sh.getRange(1, 7).setValue('Категория');
  return sh;
}

// voters: {key:{name, v:{id:'y'|'m'|'n'}, x:{id:1}}}; names: {id: 'Производитель Модель'}
// Ответы сливаются по каждому варианту: прежние ответы этого имени в других категориях
// не трогаются. Удаляется только то, что пришло в x (ответ сняли повторным нажатием).
function saveVotes(voters, names) {
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sh = sheet_();
    if (!Object.keys(voters || {}).length) return 'ok';
    var last = sh.getLastRow();
    var rows = last > 1 ? sh.getRange(2, 1, last - 1, COLS).getValues() : [];
    rows.forEach(function (r) { if (!r[6] && r[3] !== '') r[6] = category_(r[3]); });
    var now = Utilities.formatDate(new Date(), 'Europe/Andorra', 'yyyy-MM-dd HH:mm');
    Object.keys(voters).forEach(function (k0) {
      var k = String(k0).slice(0, 40), o = voters[k0] || {}, v = o.v || {}, x = o.x || {};
      var name = String(o.name || k).slice(0, 40);
      var at = {};
      rows = rows.filter(function (r) {
        if (String(r[2]) !== k) return true;
        var id = String(r[3]);
        if (x[id] && !v[id]) return false;          // ответ сняли
        if (at[id]) return false;                   // дубль
        at[id] = r; return true;
      });
      Object.keys(v).forEach(function (id0) {
        if (!LABEL[v[id0]]) return;
        var id = String(id0).slice(0, 40), lab = LABEL[v[id0]], r = at[id];
        var nm = String((names || {})[id0] || id).slice(0, 120);
        if (r) {
          if (r[5] !== lab) { r[0] = now; r[5] = lab; }
          r[1] = name; if ((names || {})[id0]) r[4] = nm;
        } else {
          rows.push([now, name, k, id, nm, lab, category_(id)]);
        }
      });
    });
    if (last > 1) sh.getRange(2, 1, last - 1, COLS).clearContent();
    if (rows.length) sh.getRange(2, 1, rows.length, COLS).setValues(rows);
    return 'ok';
  } finally {
    lock.releaseLock();
  }
}

// Прежние ответы для имён, под которыми голосуют в этом браузере (без пароля, только эти имена).
function getMine(keys) {
  keys = (keys || []).slice(0, 20).map(function (k) { return String(k).slice(0, 40); });
  var sh = sheet_(), last = sh.getLastRow();
  var rows = last > 1 ? sh.getRange(2, 1, last - 1, 6).getValues() : [];
  var code = {'Нравится': 'y', 'Возможно': 'm', 'Не подходит': 'n'};
  var out = {};
  rows.forEach(function (r) {
    var k = String(r[2]); if (keys.indexOf(k) < 0) return;
    var o = out[k] || (out[k] = {name: String(r[1]), v: {}});
    if (code[r[5]]) o.v[String(r[3])] = code[r[5]];
  });
  return out;
}

function checkPassword(pw) { return !!PASSWORD && pw === PASSWORD; }

function getAll(pw) {
  if (!PASSWORD || pw !== PASSWORD) throw new Error('bad password');
  var sh = sheet_(), last = sh.getLastRow();
  var rows = last > 1 ? sh.getRange(2, 1, last - 1, 6).getValues() : [];
  var code = {'Нравится': 'y', 'Возможно': 'm', 'Не подходит': 'n'};
  var voters = {};
  rows.forEach(function (r) {
    var k = String(r[2]); if (!k) return;
    var o = voters[k] || (voters[k] = {name: String(r[1]), v: {}, t: 0});
    if (code[r[5]]) o.v[String(r[3])] = code[r[5]];
  });
  return voters;
}

// Для страницы на GitHub Pages: запросы приходят через POST.
function doPost(e) {
  var out;
  try {
    var req = JSON.parse(e.postData.contents || '{}'), d = req.data || {};
    var result;
    if (req.action === 'save') result = saveVotes(d.voters, d.names);
    else if (req.action === 'check') result = checkPassword(d.pw);
    else if (req.action === 'all') result = getAll(d.pw);
    else if (req.action === 'mine') result = getMine(d.keys);
    else if (req.action === 'qadd') result = qAdd(d);
    else if (req.action === 'qlist') result = qList();
    else throw new Error('unknown action');
    out = {result: result};
  } catch (err) {
    out = {error: String(err && err.message || err)};
  }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}

// Один раз вручную (Run → fillCategories): проставить «Категория» у уже записанных строк.
function fillCategories() {
  var sh = sheet_(), last = sh.getLastRow();
  if (last < 2) return;
  var r = sh.getRange(2, 1, last - 1, COLS), v = r.getValues();
  v.forEach(function (x) { if (!x[6] && x[3] !== '') x[6] = category_(x[3]); });
  r.setValues(v);
}

// Вопросы для Кати (страница /katya/). Лист «Вопросы Кате»: каждая запись — отдельная строка
// (ответ, комментарий или отметка «Решено»), ничего не перезаписывается.
var QSHEET = 'Вопросы Кате';
var QCOLS = ['Время', 'ID вопроса', 'Вопрос', 'Действие', 'Выбор', 'Комментарий', 'Кто'];
function qSheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(QSHEET);
  if (!sh) { sh = ss.insertSheet(QSHEET); sh.appendRow(QCOLS); sh.setFrozenRows(1); }
  return sh;
}
var QACT = {answer: 'Ответ', done: 'Решено', reopen: 'Открыть снова', comment: 'Комментарий'};
function qAdd(d) {
  d = d || {};
  var act = QACT[d.act] ? d.act : 'comment';
  var id = String(d.id || '').slice(0, 40);
  if (!id) throw new Error('no id');
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var now = Utilities.formatDate(new Date(), 'Europe/Andorra', 'yyyy-MM-dd HH:mm');
    qSheet_().appendRow([now, id, String(d.q || '').slice(0, 200), QACT[act],
      String(d.choice || '').slice(0, 200), String(d.comment || '').slice(0, 3000), String(d.who || 'Катя').slice(0, 40)]);
    return 'ok';
  } finally {
    lock.releaseLock();
  }
}
function qList() {
  var sh = qSheet_(), last = sh.getLastRow();
  var rows = last > 1 ? sh.getRange(2, 1, last - 1, QCOLS.length).getDisplayValues() : [];
  var code = {}; Object.keys(QACT).forEach(function (k) { code[QACT[k]] = k; });
  return rows.map(function (r) {
    return {t: r[0], id: r[1], act: code[r[3]] || 'comment', choice: r[4], comment: r[5], who: r[6]};
  });
}
