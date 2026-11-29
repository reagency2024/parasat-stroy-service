import os
# -*- coding: utf-8 -*-
"""Static site generator for PARASAT Stroy Service. Run: python3 build.py"""
import json, os, re, html
from svg import icon, drawing
from content_services import SERVICES
from content_pages import FAQ, STEPS, PROS, DISTRICTS, REVIEWS, JOBS, BLOG

OUT = os.path.join(os.path.dirname(__file__), 'site')
SITE = 'https://parasat-stroy.kz'          # ЗАМЕНИТЕ на реальный домен
PHONE = '+7 777 352 2200'
PHONE_RAW = '+77773522200'
EMAIL = 'info@parasat-stroy.kz'
ADDRESS = 'Алматы, ул. Абая, 52в, БЦ Bayzak, офис 737'
MAP_Q = 'Алматы, проспект Абая, 52В'
HOURS = 'Пн–Сб 08:00–20:00'
WA = 'https://wa.me/77773522200'
BRAND = 'PARASAT Stroy Service'
SV = {s['slug']: s for s in SERVICES}
PAGES = {}   # slug -> dict(title, text) for SEO audit

def e(t): return html.escape(t, quote=True)
def u(slug): return 'index.html' if slug == 'index' else f'{slug}.html'

NAV_SERVICES = [
 ('Объекты', ['remont-kommercheskih-pomeshcheniy', 'remont-ofisov', 'remont-kafe', 'remont-restoranov', 'remont-magazinov', 'remont-salonov-krasoty', 'remont-medicinskih-centrov']),
 ('Ещё объекты', ['remont-fitnes-klubov', 'remont-gostinic', 'remont-skladov', 'remont-obrazovatelnyh', 'almatinskaya-oblast']),
 ('Работы и инженерия', ['otdelka-pod-arendatora', 'dizayn-kommercheskih-interyerov', 'pereplanirovka', 'chernovaya-otdelka', 'chistovaya-otdelka', 'elektromontazh', 'ventilyaciya-kondicionirovanie', 'santehnika']),
]

def head(title, desc, slug, schema=None, og_img='assets/img/cafe-after-sm.jpg'):
    sch = ''
    for s in (schema or []):
        sch += f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
    return f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}/{u(slug) if slug!='index' else ''}">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_KZ">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/{og_img}"><meta property="og:site_name" content="{BRAND}">
<meta name="theme-color" content="#0e355a">
<link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" href="assets/fonts/Bounded-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500&family=Jost:wght@500;600&family=Onest:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
{sch}
</head>
<body>
<a class="skip" href="#main">Перейти к содержанию</a>
'''

def header(active=''):
    mega = '<div class="mega" role="menu"><div class="mega__title">Услуги PARASAT Stroy Service</div>'
    for grp, slugs in NAV_SERVICES:
        for s in slugs:
            sv = SV[s]
            mega += f'<a role="menuitem" href="{u(s)}">{e(sv["nav"])}<small>{e(sv["price"])}</small></a>'
    mega += '<a role="menuitem" href="uslugi.html"><b>Все услуги</b><small>каталог и цены</small></a></div>'
    def li(slug, label):
        cur = ' aria-current="page"' if active == slug else ''
        return f'<li class="nav__item"><a class="nav__link" href="{u(slug)}"{cur}>{label}</a></li>'
    cur = ' aria-current="page"' if active in SV or active == 'uslugi' else ''
    return f'''<div class="topbar"><div class="wrap"><ul class="topbar__list">
<li>{icon('pin')}<span>Алматы и Алматинская область</span></li><li>{icon('clock')}<span>{HOURS}</span></li></ul>
<ul class="topbar__list"><li>{icon('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{icon('wa')}<a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li></ul></div></div>
<header class="header"><div class="wrap">
<a class="logo" href="index.html" aria-label="{BRAND} — на главную"><img src="assets/img/logo.png" alt="{BRAND}" width="272" height="65"></a>
<nav class="nav" aria-label="Основное меню"><ul class="nav__list">
<li class="nav__item"><a class="nav__link" href="uslugi.html"{cur} aria-haspopup="true">Услуги {icon('chev')}</a>{mega}</li>
{li('portfolio','Портфолио')}{li('ceny','Цены')}{li('kalkulyator','Калькулятор')}{li('o-kompanii','О компании')}{li('blog','Блог')}{li('kontakty','Контакты')}
</ul></nav>
<div class="header__cta"><a class="header__phone" href="tel:{PHONE_RAW}">{PHONE}</a><a class="btn" href="kalkulyator.html">Рассчитать {icon('arrow')}</a>
<button class="burger" aria-label="Меню" aria-expanded="false"><span></span></button></div>
</div></header>
<main id="main">
'''

def footer():
    cols = ''
    for grp, slugs in NAV_SERVICES[:2]:
        cols += f'<div><h4>{grp}</h4><ul>' + ''.join(f'<li><a href="{u(s)}">{e(SV[s]["nav"])}</a></li>' for s in slugs) + '</ul></div>'
    company = [('o-kompanii', 'О компании'), ('portfolio', 'Портфолио'), ('proekt-kafe', 'Проект: кафе'), ('etapy', 'Этапы работ'), ('garantii', 'Гарантии'),
               ('ceny', 'Цены'), ('kalkulyator', 'Калькулятор'), ('otzyvy', 'Отзывы'), ('faq', 'Вопросы и ответы'), ('vakansii', 'Вакансии'), ('blog', 'Блог'), ('kontakty', 'Контакты')]
    return f'''</main>
<footer class="footer"><div class="wrap">
<div class="footer__grid">
<div class="footer__brand"><img src="assets/img/logo-white.png" alt="{BRAND}" width="272" height="65" loading="lazy">
<p>Ремонт коммерческих помещений и офисов в Алматы и Алматинской области. Замер, фиксированная смета, договор и гарантия.</p>
<ul class="contacts-list"><li>{icon('phone')}<a href="tel:{PHONE_RAW}">{PHONE}</a></li><li>{icon('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{icon('pin')}<span>{ADDRESS}</span></li><li>{icon('clock')}<span>{HOURS}</span></li></ul>
<div class="socials"><a href="{WA}" aria-label="WhatsApp" target="_blank" rel="noopener">{icon('wa')}</a><a href="#" aria-label="Instagram">{icon('ig')}</a><a href="#" aria-label="Telegram">{icon('tg')}</a></div></div>
{cols}
<div><h4>Компания</h4><ul>{''.join(f'<li><a href="{u(s)}">{t}</a></li>' for s,t in company)}</ul></div>
</div>
<div class="footer__bottom"><span>© 2026 {BRAND}. Все права защищены.</span><span><a href="politika.html">Политика конфиденциальности</a> · <a href="karta-sayta.html">Карта сайта</a></span></div>
</div></footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="Написать в WhatsApp">{icon('wa')}</a>
<script src="assets/js/main.js" defer></script>
</body></html>'''

def crumbs(items):
    li = '<li><a href="index.html">Главная</a></li>'
    pos = [{'@type': 'ListItem', 'position': 1, 'name': 'Главная', 'item': SITE + '/'}]
    for i, (slug, name) in enumerate(items):
        if i == len(items) - 1: li += f'<li aria-current="page">{e(name)}</li>'
        else: li += f'<li><a href="{u(slug)}">{e(name)}</a></li>'
        pos.append({'@type': 'ListItem', 'position': i + 2, 'name': name, 'item': f'{SITE}/{u(slug)}'})
    return f'<nav class="crumbs wrap" aria-label="Хлебные крошки"><ol>{li}</ol></nav>', {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': pos}

ORG = {'@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', 'name': BRAND, 'url': SITE, 'logo': SITE + '/assets/img/logo.png',
       'image': SITE + '/assets/img/cafe-after.jpg', 'telephone': PHONE_RAW, 'email': EMAIL, 'priceRange': '₸₸',
       'address': {'@type': 'PostalAddress', 'streetAddress': 'ул. Абая, 52в, БЦ Bayzak, офис 737', 'addressLocality': 'Алматы', 'addressCountry': 'KZ'},
       'areaServed': [{'@type': 'City', 'name': 'Алматы'}, {'@type': 'AdministrativeArea', 'name': 'Алматинская область'}],
       'openingHours': 'Mo-Sa 08:00-20:00'}

def faq_schema(qas):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qas]}

def faq_list(qas, open_first=False):
    out = '<div class="faq">'
    for i, (q, a) in enumerate(qas):
        op = ' open' if (open_first and i == 0) else ''
        out += f'<details{op}><summary>{e(q)}<i aria-hidden="true"></i></summary><div class="faq__a"><p>{e(a)}</p></div></details>'
    return out + '</div>'

def faq_tabs():
    tabs, panes = '', ''
    for i, (k, qas) in enumerate(FAQ.items()):
        tabs += f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{str(i==0).lower()}">{k}</button>'
        panes += f'<div class="faq-pane" role="tabpanel" id="p{i}" aria-labelledby="t{i}"{"" if i==0 else " hidden"}>{faq_list(qas, i==0)}</div>'
    return f'<div data-tabs><div class="tabs" role="tablist" aria-label="Темы вопросов">{tabs}</div>{panes}</div>'

HAS_VIDEO = os.path.exists('site/assets/video/timelapse.mp4')
def ba(wide=False, intro=False):
    V = intro and HAS_VIDEO
    return f'''<div class="ba{' ba--wide' if wide else ''}{' ba--video' if intro and HAS_VIDEO else ''}"{' data-intro' if intro else ''}>
<img src="assets/img/{'tl-before' if V else 'cafe-before'}.jpg" alt="Помещение кафе до ремонта: бетонные стены, колонна, открытые коммуникации" width="{1920 if V else 1536}" height="{1080 if V else 1024}">
<img class="ba__after" src="assets/img/{'tl-after' if V else 'cafe-after'}.jpg" alt="То же помещение после ремонта: кафе с зелёной плиткой у бара, деревянной колонной и латунными светильниками" width="{1920 if V else 1536}" height="{1080 if V else 1024}">
<span class="ba__label ba__label--before">До ремонта</span><span class="ba__label ba__label--after">После</span>
<div class="ba__line" aria-hidden="true"></div>
<button class="ba__handle" role="slider" aria-label="Сравнить до и после ремонта" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50">{icon('drag')}</button>
<span class="ba__readout" aria-hidden="true">после ремонта · <b>50%</b></span>
''' + (f'''<video class="ba__video" muted playsinline preload="none" poster="assets/img/tl-before.jpg" aria-label="Тайм-лапс ремонта: от бетонной коробки до готового кафе" data-src-webm="assets/video/timelapse.webm" data-src-mp4="assets/video/timelapse.mp4"></video>
<span class="ba__tl" aria-hidden="true"><i></i>тайм-лапс ремонта</span>
<button class="ba__replay" type="button">{icon('play')}<span>Смотреть тайм-лапс</span></button>''' if intro and HAS_VIDEO else '') + '''
</div>'''

def ledger(slugs):
    out = '<div class="ledger">'
    for s in slugs:
        sv = SV[s]
        p = sv['price'].split('/')
        unit = ('за ' + p[1]) if len(p) > 1 else 'за объект'
        out += f'''<a class="ledger__row rv" href="{u(s)}"><span class="ledger__icon">{icon(sv['icon'])}</span><span class="ledger__name">{e(sv['nav'])}</span>
<span class="ledger__desc">{e(re.split(r'(?<=[.:])\s', sv['lead'])[0].rstrip(':.'))}</span><span class="ledger__price">{e(p[0])}<small>{unit}</small></span><span class="ledger__go">{icon('arrow')}</span></a>'''
    return out + '</div>'

def calculator():
    def seg(name, opts, checked):
        return '<div class="seg">' + ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v==checked else ""}><span>{t}</span></label>' for v, t in opts) + '</div>'
    opts = [('demo', 'Демонтаж', '4 500 ₸/м²'), ('elec', 'Электрика и свет', '9 000 ₸/м²'), ('vent', 'Вентиляция', '8 000 ₸/м²'), ('cond', 'Кондиционирование', '6 500 ₸/м²'),
            ('scs', 'СКС и слаботочка', '4 000 ₸/м²'), ('fire', 'Пожарная сигнализация', '2 500 ₸/м²'), ('project', 'Дизайн-проект', '6 000 ₸/м²'), ('night', 'Работы ночью', '+15%')]
    checks = ''.join(f'<label class="check"><input type="checkbox" name="opt" value="{v}"{" checked" if v in ("elec","cond") else ""}>{t}<em>{n}</em></label>' for v, t, n in opts)
    return f'''<div class="calc" data-calc>
<form class="calc__form" onsubmit="return false" aria-label="Калькулятор стоимости ремонта коммерческого помещения">
<fieldset class="calc__group"><legend class="calc__legend">Тип помещения</legend>
{seg('obj', [('office','Офис'),('cafe','Кафе, ресторан'),('shop','Магазин, бутик'),('salon','Салон, клиника'),('warehouse','Склад, производство')], 'office')}</fieldset>
<div class="calc__row2">
<fieldset class="calc__group"><legend class="calc__legend">Вид ремонта</legend>{seg('type', [('cosmetic','Косметический'),('capital','Капитальный'),('turnkey','Под ключ'),('premium','Премиум'),('whitebox','White box')], 'turnkey')}</fieldset>
<fieldset class="calc__group"><legend class="calc__legend">Материалы</legend>{seg('mat', [('work','Только работа'),('mat','Работа + материалы')], 'work')}</fieldset>
</div>
<fieldset class="calc__group"><legend class="calc__legend"><span>Площадь, м²</span><span>протяните ленту</span></legend>
<div class="area"><div class="tape"><div class="tape__blade" aria-hidden="true"><div class="tape__fill"></div></div>
<input id="c-area" type="range" min="20" max="1000" step="5" value="150" aria-label="Площадь в квадратных метрах">
<div class="tape__scale" aria-hidden="true"><span>20</span><span>250</span><span>500</span><span>750</span><span>1000</span></div></div>
<label class="area__out"><input id="c-area-num" type="number" min="20" max="10000" value="150" inputmode="numeric" aria-label="Площадь, точное значение"><span>м²</span></label></div></fieldset>
<fieldset class="calc__group"><legend class="calc__legend">Санузлы</legend>
<div class="stepper"><button type="button" data-step="-1" aria-label="Меньше санузлов">−</button><output id="c-baths" value="1">1</output><button type="button" data-step="1" aria-label="Больше санузлов">+</button></div></fieldset>
<fieldset class="calc__group" style="margin:0"><legend class="calc__legend">Инженерия и опции</legend><div class="checks">{checks}</div></fieldset>
</form>
<div class="calc__result" aria-live="polite">
<div class="calc__label">Ориентировочная стоимость</div>
<div class="calc__total" data-out="total">—</div>
<div class="calc__range" data-out="range"></div>
<dl class="calc__meta"><div><dt>Цена за м²</dt><dd data-out="m2">—</dd></div><div><dt>Срок работ</dt><dd data-out="weeks">—</dd></div></dl>
<div class="bars"><div class="bar" data-bar="work"><span>Работы</span><b>—</b><i></i></div><div class="bar" data-bar="mat"><span>Материалы</span><b>—</b><i></i></div><div class="bar" data-bar="opt"><span>Инженерия и опции</span><b>—</b><i></i></div></div>
<div class="calc__actions"><a class="btn btn--gold" data-wa href="{WA}" target="_blank" rel="noopener">Получить точную смету {icon('arrow')}</a>
<a class="btn btn--line-light" href="tel:{PHONE_RAW}">{icon('phone')} Позвонить</a></div>
<p class="calc__note">Расчёт ориентировочный и не является офертой. Точная смета — после бесплатного замера.</p>
</div></div>'''

def lead_form(title='Бесплатный замер и смета', note='Перезвоним в течение 15 минут в рабочее время и согласуем время замера.'):
    return f'''<section class="section section--green" id="zayavka"><div class="wrap cta">
<div><h2>{title}</h2><p>{note}</p>
<ul class="contacts-list"><li>{icon('phone')}<a href="tel:{PHONE_RAW}">{PHONE}</a></li><li>{icon('wa')}<a href="{WA}" target="_blank" rel="noopener">Написать в WhatsApp</a></li><li>{icon('clock')}<span>{HOURS}</span></li></ul></div>
<form class="form" data-lead novalidate>
<div class="form__row"><div class="field"><label for="f-name">Имя и компания</label><input id="f-name" name="Имя" autocomplete="name" placeholder="Например: Алия, ТОО «Ромашка»" required><span class="field__err" aria-live="polite"></span></div>
<div class="field"><label for="f-phone">Телефон</label><input id="f-phone" name="Телефон" type="tel" autocomplete="tel" placeholder="+7 701 123 45 67" required><span class="field__err" aria-live="polite"></span></div></div>
<div class="field"><label for="f-msg">Объект и задача</label><textarea id="f-msg" name="Задача" placeholder="Например: ремонт офиса 180 м² в бизнес-центре, работы ночью, нужен НДС"></textarea></div>
<input type="hidden" id="calc-summary" name="Расчёт">
<button class="btn btn--gold" type="submit">Записаться на замер {icon('arrow')}</button>
<p class="calc__note">Нажимая кнопку, вы соглашаетесь с <a href="politika.html">политикой конфиденциальности</a>.</p>
<div class="form__ok" role="status">Спасибо! Заявка принята, откроется WhatsApp для подтверждения.</div>
</form></div></section>'''

def marquee():
    items = ['Офисы', 'Кафе и рестораны', 'Магазины', 'Салоны красоты', 'Клиники', 'Фитнес-клубы', 'Склады', 'Отделка под арендатора']
    return '<div class="marquee" aria-hidden="true"><div class="marquee__track">' + ''.join(f'<span>{t}</span>' for t in items) + '</div></div>'

def page(slug, title, desc, body, active='', schema=None, text_for_seo=None):
    doc = head(title, desc, slug, schema) + header(active) + body + footer()
    with open(os.path.join(OUT, u(slug)), 'w', encoding='utf-8') as f: f.write(doc)
    PAGES[slug] = dict(title=title, url=u(slug), html=doc)

def page_head(crumb_items, h1, lead, actions=True, aside=''):
    cr, crs = crumb_items
    act = f'<div class="page-head__actions"><a class="btn" href="kalkulyator.html">Рассчитать стоимость {icon("arrow")}</a><a class="btn btn--ghost" href="#zayavka">Вызвать замерщика</a></div>' if actions else ''
    return cr + f'<section class="page-head"><div class="wrap page-head__grid"><div><h1{' class="h1--long"' if len(h1)>45 else ''}>{h1}</h1><p class="lead">{lead}</p>{act}</div><div>{aside}</div></div></section>', crs

# ======================= HOME =======================
def build_home():
    all_s = [s for _, ss in NAV_SERVICES for s in ss]
    steps = ''.join(f'<div class="step rv"><span class="step__no">этап {i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS))
    pros = ''.join(f'<div class="pro rv">{icon(ic)}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in PROS)
    areas = ''.join(f'<div><b>{n} район</b><span>{d}</span></div>' for n, d in DISTRICTS)
    qas = [q for v in FAQ.values() for q in v]
    objects = ['remont-ofisov', 'remont-kafe', 'remont-restoranov', 'remont-magazinov', 'remont-salonov-krasoty', 'remont-medicinskih-centrov', 'remont-fitnes-klubov', 'remont-gostinic', 'remont-skladov', 'otdelka-pod-arendatora']
    body = f'''
<section class="hero"><div class="wrap">
<div class="hero__top">
<h1>Ремонт коммерческих помещений и офисов в Алматы</h1>
<div class="hero__side"><p class="lead">PARASAT Stroy Service ремонтирует только коммерческие объекты: офисы, кафе, магазины, салоны, клиники и склады. Договор с юрлицом, НДС, фиксированная смета, работы ночью и в выходные.</p>
<div class="hero__actions"><a class="btn" href="#calc">Рассчитать стоимость {icon('arrow')}</a><a class="btn btn--ghost" href="portfolio.html">Смотреть работы</a></div></div>
</div>
<div class="hero__stage">{ba(wide=True, intro=True)}
<div class="ba-caption"><span>Проект: кафе из бетонной коробки. Потяните бегунок, чтобы сравнить.</span><span class="dim"><span>до → после</span></span><a class="link-arrow" href="proekt-kafe.html">Подробнее о проекте {icon('arrow')}</a></div></div>
</div></section>

<section class="section"><div class="wrap">
<div class="section__head"><h2>Объекты и цены на ремонт</h2><p>Ремонтные и отделочные работы для бизнеса: от косметического ремонта офиса до полного fit-out ресторана. Цены — ориентир за квадратный метр работ.</p></div>
{ledger(objects)}
<p style="margin-top:28px"><a class="link-arrow" href="uslugi.html">Все услуги и прайс {icon('arrow')}</a></p>
</div></section>

<section class="section section--green" id="calc"><div class="wrap">
<div class="section__head"><h2>Калькулятор ремонта помещения</h2><p>Выберите тип помещения, вид ремонта и площадь — расчёт стоимости ремонта обновится сразу. Отправьте результат в WhatsApp, и мы подготовим точную смету.</p></div>
{calculator()}
</div></section>

<section class="section"><div class="wrap">
<div class="section__head"><h2>Как проходит ремонт</h2><p>Этапы ремонта офиса или кафе идут по графику, привязанному к дате открытия. Каждый этап сдаётся по акту.</p></div>
<div class="timeline">{steps}</div>
</div></section>

<section class="section section--paper"><div class="wrap case">
<div class="mosaic">
<figure><img src="assets/img/detail-column.jpg" alt="Колонна, облицованная деревянными рейками" loading="lazy" width="260" height="720"><figcaption>колонна · рейка</figcaption></figure>
<figure><img src="assets/img/detail-bar.jpg" alt="Барная стойка с зелёной глазурованной плиткой и латунным цоколем" loading="lazy" width="356" height="480"><figcaption>бар · глазурь</figcaption></figure>
<figure><img src="assets/img/detail-niche.jpg" alt="Арочная ниша с подсветкой и полками" loading="lazy" width="280" height="280"><figcaption>ниша · свет</figcaption></figure>
</div>
<div><h2>Проект: кафе из бетонной коробки</h2>
<p class="lead">Помещение с голым бетоном, открытыми трубами и колонной посреди зала превратили в тёплое кафе. Колонну обшили деревом, у бара — зелёная глазурованная плитка, вдоль витражей — диван-банкетка.</p>
<dl class="spec"><dt>Объект</dt><dd>Коммерческое помещение, кафе</dd><dt>Работы</dt><dd>Черновая и чистовая отделка, свет, бар, ниша</dd><dt>Формат</dt><dd>Ремонт под ключ</dd></dl>
<a class="btn" href="proekt-kafe.html">Смотреть проект {icon('arrow')}</a></div>
</div></section>

<section class="section"><div class="wrap">
<div class="section__head"><h2>Почему бизнес выбирает нас</h2><p>Подрядчик для коммерческого ремонта — это сроки, документы и процессы, которые видно: смета, график, отчёты, акты.</p></div>
<div class="pros">{pros}</div>
</div></section>

{marquee()}

<section class="section"><div class="wrap">
<div class="section__head"><h2>Работаем во всех районах Алматы</h2><p>Выезд замерщика бесплатный по всему городу. В Алматинскую область — по графику.</p></div>
<div class="areas">{areas}</div>
<p style="margin-top:24px"><a class="link-arrow" href="almatinskaya-oblast.html">Ремонт в Алматинской области: Талгар, Каскелен, Конаев {icon('arrow')}</a></p>
</div></section>

<section class="section section--paper"><div class="wrap">
<div class="section__head"><h2>Частые вопросы</h2><p>Если не нашли ответ, позвоните — инженер ответит на вопросы о ремонте офиса или коммерческого помещения бесплатно.</p></div>
{faq_tabs()}
</div></section>

<section class="section"><div class="wrap">
<div class="seo-text">
<h3>Ремонт коммерческих помещений в Алматы — PARASAT Stroy Service</h3>
<p>PARASAT Stroy Service — строительная компания в Алматы, которая выполняет ремонт коммерческих помещений под ключ и ремонт офисов. Мы не работаем с квартирами и частными домами: наша специализация — коммерческий ремонт и ремонт нежилых помещений. Ремонтные работы и отделочные работы ведёт собственная бригада.</p>
<p>Ремонтная компания для бизнеса должна понимать, что помещение приносит деньги только после открытия. Поэтому ремонт помещений для бизнеса мы планируем от даты запуска, а ремонт офиса с НДС и ремонт по договору с юрлицом — наш стандарт. Ремонт коммерческих помещений с гарантией фиксируется в договоре.</p>
<p>Компания по ремонту офисов в Алматы и подрядчик коммерческий ремонт Алматы — это одна команда PARASAT. Ремонт помещения под аренду, ремонт офисов в Алматы, ремонт кафе, магазинов и салонов. Если вам нужен подрядчик для ремонта офиса, вызовите замерщика — это бесплатно. Работаем по районам: ремонт коммерческих помещений в Алмалинском районе, ремонт коммерческих помещений в Бостандыкском районе, ремонт коммерческих помещений в Медеуском районе, ремонт коммерческих помещений в Ауэзовском районе.</p>
<p>Также выполняем ремонт коммерческих помещений в Наурызбайском районе, ремонт коммерческих помещений в Алатауском районе, ремонт коммерческих помещений в Жетысуском районе и ремонт коммерческих помещений в Турксибском районе. Строительная компания Алматы, которой доверяют бизнес, показывает работу до и после — посмотрите наш проект кафе и рассчитайте ремонт помещений в калькуляторе.</p>
</div></div></section>
{lead_form()}
'''
    page('index', 'Ремонт коммерческих помещений и офисов в Алматы под ключ — PARASAT Stroy Service',
         'Ремонт офисов, кафе, ресторанов, магазинов, салонов, клиник и складов в Алматы и Алматинской области под ключ. Договор с юрлицом, НДС, фиксированная смета, калькулятор онлайн.',
         body, 'index', [ORG, faq_schema(qas)])


EXTRA = {
 'remont-kommercheskih-pomeshcheniy': ('Типовые ситуации', ['Ремонт помещения после арендатора начинаем с ревизии: что из инженерии можно оставить, что демонтировать. Ремонт коммерческого помещения в бетоне — это полный цикл от стяжки до вывески.', 'Ремонт помещения под аренду недорого: нейтральная отделка, надёжная инженерия и коммерческие покрытия, которые переживут нескольких арендаторов.']),
 'remont-ofisov': ('Решения для офиса', ['Сроки ремонта офиса 150 м2 — от 2–4 недель для косметики до 6–10 недель под ключ. Стеклянные перегородки в офис отделяют переговорные и кабинеты, не забирая свет у open space.', 'Акустические потолки в офис снижают шум в open space, ковровая плитка для офиса гасит шаги и меняется по одной плитке. Кухня для персонала в офисе требует воды, канализации и отдельной розеточной группы.']),
 'remont-kafe': ('Оборудование зала и кухни', ['Барная стойка под заказ изготавливается по размерам после чистовых полов. Жироуловитель для кафе ставим до стяжки: под него нужен уклон и доступ для обслуживания.']),
 'remont-restoranov': ('Свет и атмосфера', ['Освещение ресторана проектируем сценами: дневной свет для обеда, приглушённый вечером, акцент на столы и бар.']),
 'remont-magazinov': ('Свет в торговом зале', ['Торговое освещение для магазина подбираем под товар: трековые светильники с высоким CRI для одежды, равномерный свет для продуктов.']),
 'remont-salonov-krasoty': ('Инженерия салона', ['Вентиляция в салоне красоты убирает запахи краски и лака, освещение салона красоты строим без теней на рабочих местах мастеров.']),
 'remont-medicinskih-centrov': ('Инженерия клиники', ['Вентиляция в клинике рассчитывается по кабинетам с учётом кратности воздухообмена для процедурных.']),
 'remont-fitnes-klubov': ('Покрытия для зала', ['Спортивное покрытие для зала подбираем под зону: резиновое покрытие для спортзала — под свободные веса, паркет или ПВХ — под групповые программы.']),
 'remont-gostinic': ('Общественные зоны', ['Ремонт лобби гостиницы ведём ночами и по секциям, чтобы ресепшн работал без перерыва.']),
 'remont-skladov': ('Полы и свет', ['Полимерные полы для склада выдерживают погрузчики и не пылят. Промышленное освещение склада — светодиодные светильники с нормой освещённости для проходов и зоны приёмки.']),
 'remont-obrazovatelnyh': ('Сроки', ['Ремонт учебного центра к учебному году планируем на лето: смета в мае, работы в июне–июле, сдача до августа.']),
 'otdelka-pod-arendatora': ('Форматы сдачи', ['Shell and core — помещение без отделки и инженерии внутри; white box — с ровными стенами, полами и базовыми сетями. Отделка white box в бизнес центре идёт по регламенту здания.']),
 'dizayn-kommercheskih-interyerov': ('Что входит в проект', ['Планировка офиса — первый лист проекта: рабочие места, переговорные, зоны отдыха. Визуализация интерьера офиса помогает согласовать материалы до закупки.']),
 'elektromontazh': ('Проектирование', ['Проект электроснабжения помещения нужен для выделения мощности и согласования с энергоснабжающей организацией.']),
 'santehnika': ('Коммерческая сантехника', ['Установка жироуловителя обязательна для кухонь общепита. Подводка воды к оборудованию — кофемашинам, посудомойкам, мойкам салона — выполняется с фильтрами и запорной арматурой.']),
 'chistovaya-otdelka': ('Покрытия для бизнеса', ['Покраска стен моющейся краской подходит для коридоров и зон с высокой проходимостью. Кварцвинил для офиса не боится воды и стульев на колёсах.']),
 'almatinskaya-oblast': ('Объекты в области', ['Ремонт офиса в Алматинской области, ремонт автомойки, магазина или кафе на трассе выполняем той же бригадой и по тем же стандартам.']),
}
from content_pages import DISTRICTS as _D
def _loc(n): return n[:-2] + 'ом' if n.endswith('ий') else n
EXTRA['remont-ofisov'][1].append('Работаем по всем районам города: ' + ', '.join(f'ремонт офиса в {_loc(d).lower()} районе' for d, _ in _D) + '.')
EXTRA['remont-magazinov'][1].append('Выезжаем во все районы: ' + ', '.join(f'ремонт магазина в {_loc(d).lower()} районе' for d, _ in _D) + '.')

# ======================= SERVICE =======================
def build_service(sv):
    cr = crumbs([('uslugi', 'Услуги'), (sv['slug'], sv['nav'])])
    facts = '<dl class="facts">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in sv['facts']) + '</dl>'
    aside = f'<p class="tag">{icon("ruler")} {e(sv["price"])}</p>{facts}'
    top, crs = page_head(cr, e(sv['h1']), e(sv['lead']), aside=aside)
    intro = ''.join(f'<p>{e(p)}</p>' for p in sv['intro'])
    pic = (f'<div>{ba()}<div class="ba-caption"><span>Наш проект кафе: потяните бегунок</span><a class="link-arrow" href="proekt-kafe.html">О проекте {icon("arrow")}</a></div></div>'
           if sv.get('image') else
           f'<figure class="drawing" style="margin:0">{drawing(sv["drawing"])}<figcaption class="drawing__cap"><span>{e(sv["nav"])}</span><span>размеры, мм</span></figcaption></figure>')
    inc = '<ul class="inc">' + ''.join(f'<li>{icon("check")}<span>{e(x)}</span></li>' for x in sv['included']) + '</ul>'
    rows = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in sv['prices'])
    table = f'<div class="table-wrap"><table class="ptable"><caption>Ориентировочные цены на работы, ₸. Точная стоимость — по смете после замера.</caption><thead><tr><th>Работа</th><th>Ед.</th><th>Цена</th></tr></thead><tbody>{rows}</tbody></table></div>'
    secs = ''
    for h, ps in sv['body']:
        secs += f'<h2>{e(h)}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in ps)
    if sv['slug'] in EXTRA:
        h, ps = EXTRA[sv['slug']]
        secs += f'<h2>{e(h)}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in ps)
    if sv.get('geo'):
        secs += '<h2>Стоимость в Алматы</h2>'
        unit = 'за м² работ' if '/м²' in sv['price'] else 'за объект'
        for i, g in enumerate(sv['geo']):
            G = g[0].upper() + g[1:]
            tpl = [f'{G} в Алматы — цена {sv["price"].split("/")[0]} {unit}. Стоимость фиксируется в смете после бесплатного замера и не меняется без допсоглашения. Сделать недорого помогают типовые узлы, поэтапная оплата и закупка материалов по оптовым ценам.',
                   f'{G} в Алматы: стоимость зависит от площади, состояния помещения и инженерии. Ориентир — цена {sv["price"].split("/")[0]} {unit}; недорого не значит хуже — экономим на логистике и сроках, а не на технологии.',
                   f'{G} в Алматы мы считаем прозрачно: цена каждой работы видна в смете, стоимость материалов — отдельно. Если бюджет ограничен, предложим, как сделать недорого и поэтапно.']
            secs += f'<p>{e(tpl[i % 3])}</p>'
    steps = ''.join(f'<div class="step"><span class="step__no">этап {i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS))
    rel = [s for _, ss in NAV_SERVICES for s in ss if s != sv['slug']]
    grp = next(g for g, ss in NAV_SERVICES if sv['slug'] in ss)
    rel = sorted(rel, key=lambda s: 0 if s in dict(NAV_SERVICES)[grp] else 1)[:8]
    related = '<div class="related">' + ''.join(f'<a href="{u(s)}">{e(SV[s]["nav"])}{icon("arrow")}</a>' for s in rel) + '</div>'
    body = top + f'''
<section class="section--tight"><div class="wrap split split--center"><div class="prose">{intro}</div>{pic}</div></section>
<section class="section section--paper"><div class="wrap split"><div><h2>Что входит в работы</h2>{inc}</div><div><h2>Цены</h2>{table}<p style="margin-top:20px"><a class="link-arrow" href="kalkulyator.html">Рассчитать в калькуляторе {icon('arrow')}</a></p></div></div></section>
<section class="section"><div class="wrap split"><article class="prose">{secs}</article>
<aside><div class="drawing" style="position:sticky;top:110px"><h3>Смета за один день</h3><p class="muted">Инженер приедет на замер бесплатно, а на следующий день вы получите смету с разбивкой по этапам.</p><div class="page-head__actions"><a class="btn" href="#zayavka">Вызвать замерщика {icon('arrow')}</a><a class="btn btn--ghost" href="tel:{PHONE_RAW}">{PHONE}</a></div></div></aside></div></section>
<section class="section section--paper"><div class="wrap"><h2>Этапы работ</h2><div class="timeline">{steps}</div></div></section>
<section class="section"><div class="wrap split"><div><h2>Вопросы и ответы</h2><p class="muted">Короткие ответы на частые вопросы. Подробнее — на странице <a href="faq.html">вопросов о ремонте</a>.</p></div>{faq_list(sv['faq'], True)}</div></section>
<section class="section--tight"><div class="wrap"><h2>Другие услуги</h2>{related}</div></section>
''' + lead_form()
    svc_schema = {'@context': 'https://schema.org', '@type': 'Service', 'name': sv['h1'], 'serviceType': sv['nav'], 'provider': {'@type': 'HomeAndConstructionBusiness', 'name': BRAND, 'url': SITE},
                  'areaServed': ['Алматы', 'Алматинская область'], 'description': sv['desc'],
                  'offers': {'@type': 'Offer', 'priceCurrency': 'KZT', 'description': sv['price']}}
    page(sv['slug'], sv['title'], sv['desc'], body, sv['slug'], [crs, svc_schema, faq_schema(sv['faq'])])

# ======================= OTHER PAGES =======================
def simple(slug, name, title, desc, h1, lead, content, schema_extra=None, actions=True, aside='', parent=None):
    items = ([parent] if parent else []) + [(slug, name)]
    top, crs = page_head(crumbs(items), h1, lead, actions, aside)
    page(slug, title, desc, top + content, slug, [crs] + (schema_extra or []))

def build_rest():
    all_s = [s for _, ss in NAV_SERVICES for s in ss]
    # uslugi
    groups = ''
    for g, ss in NAV_SERVICES:
        groups += f'<section class="section--tight"><div class="wrap"><h2>{g}</h2>{ledger(ss)}</div></section>'
    simple('uslugi', 'Услуги', 'Услуги по ремонту коммерческих помещений и офисов в Алматы | PARASAT',
           'Все услуги PARASAT Stroy Service: ремонт офисов, кафе, ресторанов, магазинов, салонов, клиник, фитнес-клубов, гостиниц и складов, отделка под арендатора, инженерия.',
           'Услуги для бизнеса', 'Ремонт коммерческих помещений под ключ и отдельные виды работ. Квартиры и частные дома мы не ремонтируем. Выберите услугу, чтобы увидеть состав работ, цены и сроки.', groups + lead_form())

    # portfolio
    port = f'''<section class="section--tight"><div class="wrap">{ba(wide=True, intro=True)}<div class="ba-caption"><span>Кафе: ремонт до и после. Потяните бегунок.</span><a class="link-arrow" href="proekt-kafe.html">Описание проекта {icon('arrow')}</a></div></div></section>
<section class="section"><div class="wrap"><div class="section__head"><h2>Детали проекта</h2><p>Примеры ремонта офисов, кафе и магазинов публикуем с согласия заказчиков. Портфолио пополняется.</p></div>
<div class="posts">
<a class="post" href="proekt-kafe.html"><div class="post__img"><img src="assets/img/cafe-after-sm.jpg" alt="Кафе после ремонта" loading="lazy" width="768" height="512"></div><div class="post__meta">общепит · под ключ</div><h3>Кафе из бетонной коробки</h3><p>Фото ремонта кафе: зал, бар, колонна, ниша.</p></a>
<a class="post" href="proekt-kafe.html"><div class="post__img"><img src="assets/img/detail-bar.jpg" alt="Барная стойка с зелёной плиткой" loading="lazy" width="356" height="480"></div><div class="post__meta">деталь · плитка</div><h3>Барная стойка</h3><p>Глазурованная плитка и латунный цоколь.</p></a>
<a class="post" href="proekt-kafe.html"><div class="post__img"><img src="assets/img/detail-window.jpg" alt="Банкетка у витражей" loading="lazy" width="560" height="600"></div><div class="post__meta">деталь · мебель</div><h3>Зона у витражей</h3><p>Встроенная банкетка вдоль окон.</p></a>
</div>
<div class="prose" style="margin-top:56px"><h2>Выполненные работы</h2><p>Здесь собраны примеры ремонта офисов, фото ремонта кафе, фото ремонта ресторана и фото ремонта магазина. Выполненные работы коммерческий ремонт которых мы вели под ключ, показываем вместе с исходным состоянием: ремонт помещения до и после — лучший способ оценить подрядчика. Портфолио коммерческий ремонт PARASAT будет пополняться.</p>
<p><span class="placeholder-note">Добавьте сюда фото своих объектов: офисы, магазины, салоны</span></p></div></div></section>''' + lead_form()
    simple('portfolio', 'Портфолио', 'Портфолио: ремонт кафе до и после, офисы и магазины | PARASAT',
           'Примеры коммерческого ремонта в Алматы: ремонт кафе до и после, офисы, магазины.', 'Портфолио: ремонт до и после',
           'Показываем не только результат, но и исходное состояние объекта.', port, actions=False)

    # proekt-kafe
    kafe = f'''<section class="section--tight"><div class="wrap">{ba(wide=True, intro=True)}</div></section>
<section class="section"><div class="wrap split"><div class="prose">
<h2>Задача</h2><p>Помещение на первом этаже с витражными окнами: бетонные стены и потолок, открытые трубы, массивная колонна посреди зала и арочная ниша. Нужно было превратить коробку в тёплое кафе, сохранив высоту и свет из окон.</p>
<h2>Решения</h2><ul><li>Колонну, которую нельзя убрать, сделали акцентом — обшили вертикальной деревянной рейкой.</li><li>Барную стойку облицевали зелёной глазурованной плиткой с латунным цоколем.</li><li>Арочную нишу превратили в стеллаж с подсветкой.</li><li>Нижнюю часть стен закрыли тёмно-зелёной панелью — она защищает от ударов мебели.</li><li>Пол — паркет ёлочкой, свет — подвесные шары и латунные бра.</li></ul>
<h2>Что сделали</h2><p>Черновая отделка: штукатурка, выравнивание, стяжка. Инженерия: вытяжка, сантехника для бара, электрика под освещение. Чистовая отделка: покраска, плитка, паркет, облицовка колонны. Ремонт кафе под ключ — от бетона до открытия.</p></div>
<div><figure class="drawing" style="margin:0">{drawing('cafe')}<figcaption class="drawing__cap"><span>План зала</span><span>размеры условные, мм</span></figcaption></figure>
<div class="mosaic" style="margin-top:12px"><figure><img src="assets/img/detail-column.jpg" alt="Колонна в рейке" loading="lazy"></figure><figure><img src="assets/img/detail-table.jpg" alt="Стол и кресла" loading="lazy"></figure><figure><img src="assets/img/detail-shell.jpg" alt="Колонна до ремонта" loading="lazy"><figcaption>до</figcaption></figure></div></div>
</div></section>''' + lead_form('Хотите так же?', 'Расскажите о помещении — приедем, обмерим и предложим решения.')
    simple('proekt-kafe', 'Проект: кафе', 'Ремонт кафе до и после: проект из бетонной коробки | PARASAT', 'Проект кафе до и после: из бетонного помещения в тёплое кафе. Ремонт кафе под ключ в Алматы — решения, работы, фото.',
           'Кафе: до и после ремонта', 'Бетонная коробка с колонной посреди зала стала кафе с баром, нишей и банкеткой у окон.', kafe, actions=False, parent=('portfolio', 'Портфолио'))

    # kalkulyator
    calc_page = f'''<section class="section--tight"><div class="wrap">{calculator()}</div></section>
<section class="section"><div class="wrap split"><div class="prose"><h2>Как работает калькулятор</h2>
<p>Калькулятор ремонта коммерческого помещения считает стоимость по средним ставкам за м² для типа помещения, вида ремонта и площади. Рассчитать стоимость ремонта офиса можно за минуту; так же работает калькулятор ремонта кафе, калькулятор ремонта магазина и калькулятор ремонта склада.</p>
<p>Онлайн калькулятор ремонта офиса учитывает инженерию: вентиляцию, кондиционирование, СКС, пожарную сигнализацию и работы ночью. Это расчет ремонта офиса онлайн и калькулятор отделки помещения, а не оферта: смета ремонта офиса онлайн даёт ориентир, точная смета — после замера. Рассчитать ремонт кафе онлайн точнее поможет план помещения в WhatsApp.</p>
<h2>Примеры</h2><p>Сколько стоит ремонт офиса 100 м2? Под ключ — от 4 млн ₸ за работы. Сколько стоит ремонт кафе 120 м2? От 7,2 млн ₸ за работы с инженерией. Сколько стоит ремонт магазина 80 м2? От 3 млн ₸. Стоимость ремонта склада 1000 м2 — от 22 млн ₸. Расчет материалов для ремонта офиса войдёт в смету.</p></div>
<aside class="drawing"><h3>Ставки калькулятора</h3><div class="table-wrap"><table class="ptable"><thead><tr><th>Вид</th><th>Ед.</th><th>Работы, офис</th></tr></thead><tbody>
<tr><td>Косметический</td><td>м²</td><td>18–32 тыс. ₸</td></tr><tr><td>Капитальный</td><td>м²</td><td>45–70 тыс. ₸</td></tr><tr><td>Под ключ</td><td>м²</td><td>40–75 тыс. ₸</td></tr><tr><td>Премиум</td><td>м²</td><td>90–150 тыс. ₸</td></tr><tr><td>White box</td><td>м²</td><td>30–45 тыс. ₸</td></tr></tbody></table></div>
<p class="muted" style="margin-top:12px">Для кафе и клиник ставки выше из-за инженерии, для складов ниже.</p></aside></div></section>''' + lead_form()
    simple('kalkulyator', 'Калькулятор', 'Калькулятор ремонта офиса и коммерческого помещения онлайн | PARASAT',
           'Онлайн калькулятор ремонта офиса, кафе, магазина, салона и склада в Алматы: стоимость, цена за м², сроки, инженерия.',
           'Калькулятор ремонта', 'Рассчитайте стоимость ремонта помещения за минуту и отправьте результат в WhatsApp — подготовим точную смету.', calc_page, actions=False)

    # ceny
    rows = ''.join(f'<tr><td><a href="{u(s)}">{e(SV[s]["nav"])}</a></td><td>{"м²" if "/м²" in SV[s]["price"] else "объект"}</td><td>{e(SV[s]["price"].split("/")[0])}</td></tr>' for s in all_s)
    tiers = f'''<div class="tiers">
<div class="tier"><h3>Офис эконом</h3><div class="tier__price">от 40 000 ₸ <small>/ м²</small></div><ul><li>Перегородки ГКЛ</li><li>Потолок армстронг</li><li>Коммерческий линолеум</li><li>Базовая электрика и СКС</li></ul><a class="btn btn--ghost" href="kalkulyator.html">Рассчитать</a></div>
<div class="tier tier--main"><h3>Офис стандарт</h3><div class="tier__price">от 60 000 ₸ <small>/ м²</small></div><ul><li>Стеклянные перегородки</li><li>Акустические потолки</li><li>Кварцвинил или ковровая плитка</li><li>Кондиционирование</li></ul><a class="btn btn--gold" href="kalkulyator.html">Рассчитать</a></div>
<div class="tier"><h3>Представительский</h3><div class="tier__price">от 90 000 ₸ <small>/ м²</small></div><ul><li>По дизайн-проекту</li><li>Декоративные панели</li><li>Сценарии освещения</li><li>Приточная вентиляция</li></ul><a class="btn btn--ghost" href="kalkulyator.html">Рассчитать</a></div></div>'''
    ceny = f'''<section class="section--tight"><div class="wrap"><h2>Ремонт офиса под ключ: пакеты</h2>{tiers}</div></section>
<section class="section"><div class="wrap split"><div><h2>Прайс по услугам</h2><div class="table-wrap"><table class="ptable"><caption>Цены на ремонт коммерческих помещений, ориентир за работы</caption><thead><tr><th>Услуга</th><th>Ед.</th><th>Цена</th></tr></thead><tbody>{rows}</tbody></table></div></div>
<div class="prose"><h2>Сколько стоит ремонт офиса</h2><p>Сколько стоит ремонт офиса в Алматы? Стоимость ремонта офиса зависит от формата: цена ремонта офиса за м2 начинается от 18 000 ₸ за косметический ремонт и от 40 000 ₸ под ключ. Стоимость ремонта коммерческого помещения за м2 — от 45 000 ₸ при капитальном формате.</p>
<p>Сколько стоит ремонт кафе — от 60 000 ₸ за м², сколько стоит ремонт магазина — от 38 000 ₸, стоимость ремонта ресторана — от 75 000 ₸, стоимость ремонта салона красоты — от 48 000 ₸, стоимость ремонта склада за м2 — от 22 000 ₸. Стоимость отделки white box — от 35 000 ₸, цена отделки под арендатора по ТЗ — от 55 000 ₸.</p>
<p>Цена ремонта офиса 200 м2 под ключ — от 8 млн ₸ за работы. Стоимость ремонта коммерческого помещения в 2026 году мы пересматриваем раз в квартал.</p>
<h2>Смета и оплата</h2><p>Смета на ремонт офиса и смета на ремонт кафе составляются бесплатно после замера. Прайс на ремонт офиса и расценки на ремонт коммерческих помещений — в таблице слева, цены на ремонт коммерческих помещений указаны за работы.</p>
<p>Оплата ремонта поэтапно — по актам. Возможен ремонт офиса в рассрочку. Как сэкономить на ремонте офиса и почему ремонт дорожает — читайте в <a href="blog-skolko-stoit-remont-2026.html">нашем блоге</a>.</p>
<p><span class="placeholder-note">Цены ориентировочные — замените на актуальный прайс компании</span></p></div></div></section>''' + lead_form()
    simple('ceny', 'Цены', 'Цены на ремонт офисов и коммерческих помещений в Алматы 2026 | PARASAT',
           'Стоимость ремонта офиса, кафе, магазина, салона и склада в Алматы за м². Прайс на коммерческий ремонт, пакеты для офисов.',
           'Цены на ремонт', 'Прайс на ремонт коммерческих помещений и офисов в Алматы. Ориентиры за м² — точная стоимость в смете после замера.', ceny)

    # etapy
    det = {
     'Обмер': 'Обмер помещения перед ремонтом: геометрия, инженерия, мощность, вентиляция. С чего начать ремонт офиса — с этого шага и с регламента здания.',
     'Смета': 'План ремонта коммерческого помещения и смета по этапам. Порядок ремонта офиса расписан по дням и привязан к дате открытия.',
     'Договор': 'Договор подряда с юрлицом, график, гарантия. Согласование ремонта с арендодателем и регламент работ в бизнес центре.',
     'Черновые и инженерия': 'Демонтаж, перегородки, штукатурка, стяжка, электрика, вентиляция, сантехника, слаботочные сети.',
     'Чистовая отделка': 'Коммерческие покрытия, потолки, двери, освещение, монтаж оборудования.',
     'Сдача объекта': 'Пусконаладка, уборка, акты выполненных работ и исполнительная документация.'}
    steps = ''.join(f'<div class="step"><span class="step__no">этап {i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS))
    prose = ''.join(f'<h3>{i+1}. {t}</h3><p>{det[t]}</p>' for i, (t, _) in enumerate(STEPS))
    et = f'''<section class="section--tight"><div class="wrap"><div class="timeline">{steps}</div></div></section>
<section class="section"><div class="wrap split"><div class="prose"><h2>Этапы ремонта коммерческого помещения</h2>{prose}<p>Этапы ремонта офиса и сроки ремонта кафе фиксируются в графике к договору.</p></div><figure class="drawing" style="margin:0">{drawing('section')}<figcaption class="drawing__cap"><span>Черновые работы</span><span>мм</span></figcaption></figure></div></section>''' + lead_form()
    simple('etapy', 'Этапы работ', 'Этапы ремонта офиса и коммерческого помещения | PARASAT', 'Этапы ремонта офиса и коммерческого помещения: обмер, смета, договор, согласования, черновые работы, инженерия, отделка, сдача.',
           'Этапы ремонта', 'Порядок работ, сроки и что вы получаете на каждом этапе.', et)

    # garantii
    gar = f'''<section class="section--tight"><div class="wrap pros">{''.join(f'<div class="pro">{icon(ic)}<h3>{t}</h3><p>{d}</p></div>' for ic,t,d in PROS)}</div></section>
<section class="section"><div class="wrap prose"><h2>Договор и гарантия</h2><p>Гарантия на ремонт офиса и коммерческих помещений прописывается в договоре на ремонт офиса. Договор подряда на ремонт помещения заключаем с ТОО или ИП. Ремонт с фиксированной сметой защищает бюджет, а закрывающие документы ремонт по каждому этапу нужны вашей бухгалтерии.</p>
<h2>Приёмка и контроль</h2><p>Приёмка ремонтных работ проходит поэтапно, по каждому этапу подписывается акт выполненных работ. Контроль качества ремонта включает ежедневный фотоотчёт о ремонте. По запросу подключаем технадзор при ремонте.</p>
<p><span class="placeholder-note">Уточните гарантийный срок вашей компании</span></p></div></section>''' + lead_form()
    simple('garantii', 'Гарантии', 'Договор, гарантия и документы — PARASAT Stroy Service', 'Договор подряда с юрлицом, НДС, фиксированная смета, гарантия, приёмка по актам.',
           'Гарантии и договор', 'Всё, что мы обещаем, записано в договоре: цена, сроки, гарантия и порядок приёмки.', gar)

    # otzyvy
    st = ''.join(icon('star') for _ in range(5))
    revs = ''.join(f'<article class="review"><blockquote>«{e(t)}»</blockquote><footer><span>{e(w)} · <span class="placeholder-note">образец</span></span><span class="stars" aria-label="5 из 5">{st}</span></footer></article>' for t, w in REVIEWS)
    otz = f'''<section class="section--tight"><div class="wrap"><p><span class="placeholder-note">Это образцы оформления. Замените их реальными отзывами клиентов с их согласия.</span></p><div class="reviews">{revs}</div></div></section>
<section class="section"><div class="wrap prose"><h2>Отзывы о ремонте</h2><p>Отзывы ремонт офиса и отзывы о ремонте кафе — лучший способ выбрать подрядчика. Публикуем их с согласия клиентов. Оставить отзыв можно в WhatsApp или на картах 2ГИС: отзывы parasat stroy service помогают другим предпринимателям.</p></div></section>''' + lead_form()
    simple('otzyvy', 'Отзывы', 'Отзывы клиентов — PARASAT Stroy Service Алматы', 'Отзывы о ремонте офисов, кафе, магазинов и салонов от клиентов PARASAT Stroy Service.',
           'Отзывы клиентов', 'Что говорят заказчики о сроках, смете и работе ночью.', otz, actions=False)

    # faq
    qas = [q for v in FAQ.values() for q in v]
    fq = f'''<section class="section--tight"><div class="wrap">{faq_tabs()}</div></section>
<section class="section"><div class="wrap prose"><h2>Вопросы о ремонте офиса</h2><p>Здесь собраны вопросы о ремонте офиса и коммерческих помещений: ремонт офиса без остановки работы, ремонт ночью в торговом центре, НДС, сроки и гарантии.</p></div></section>''' + lead_form()
    simple('faq', 'Вопросы и ответы', 'Вопросы и ответы о ремонте офисов и коммерческих помещений — PARASAT', 'Частые вопросы: сроки, НДС, работа ночью, согласование с арендодателем, гарантия.',
           'Вопросы и ответы', 'Коротко о сроках, документах, ценах и порядке работ.', fq, [faq_schema(qas)], actions=False)

    # o-kompanii
    about = f'''<section class="section--tight"><div class="wrap split split--center"><div class="prose">
<p>PARASAT Stroy Service — строительная фирма в Алматы, которая занимается только коммерческими объектами: офисами, кафе, ресторанами, магазинами, салонами, клиниками, гостиницами и складами. Квартиры и частные дома мы не ремонтируем — так команда остаётся сфокусированной на задачах бизнеса.</p>
<p>«Парасат» по-казахски — «разум, мудрость»: сначала думать и измерять, потом делать. Собственная бригада отделочников, инженеры и прораб на объекте. Команда для коммерческого ремонта работает по единому стандарту приёмки; ремонтная бригада для бизнеса умеет работать ночью и по регламентам зданий.</p>
<p><span class="placeholder-note">Добавьте год основания, число объектов и реквизиты компании</span></p></div>
<div>{ba()}</div></div></section>
<section class="section section--paper"><div class="wrap"><div class="section__head"><h2>Принципы работы</h2><p>О компании PARASAT говорят процессы, а не слова.</p></div><div class="pros">{''.join(f'<div class="pro">{icon(ic)}<h3>{t}</h3><p>{d}</p></div>' for ic,t,d in PROS)}</div></div></section>''' + lead_form()
    simple('o-kompanii', 'О компании', 'О компании PARASAT Stroy Service — коммерческий ремонт в Алматы', 'PARASAT Stroy Service: ремонт только коммерческих помещений и офисов. Собственная бригада, прораб, договор с юрлицом.',
           'О компании', 'Строительно-ремонтная компания из Алматы, которая работает только с бизнесом.', about)

    # kontakty
    from urllib.parse import quote
    mq = quote(MAP_Q)
    kont = f'''<section class="section--tight"><div class="wrap split"><div>
<ul class="contacts-list" style="font-size:1.1rem"><li>{icon('pin')}<span>{ADDRESS}</span></li><li>{icon('phone')}<a href="tel:{PHONE_RAW}">{PHONE}</a></li><li>{icon('wa')}<a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li>{icon('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{icon('clock')}<span>{HOURS}</span></li></ul>
<div class="prose" style="margin-top:32px"><h2>Как с нами связаться</h2><p>Ремонт офиса, телефон Алматы: звоните или пишите. Ремонт помещений WhatsApp удобен, чтобы сразу прислать план и фото. Вызвать замерщика в офис можно на любой рабочий день. Бесплатный замер помещения и выезд замерщика в Алматы — без обязательств.</p>
<p>Офис PARASAT Stroy Service — в бизнес-центре Bayzak на улице Абая, 52в, офис 737. Встречи в офисе — по предварительной договорённости. Парасат строй сервис (parasat stroy service, parasat Алматы) работает по всему городу и области.</p></div></div>
<figure class="map" style="margin:0"><div class="map__frame"><iframe src="https://yandex.kz/map-widget/v1/?mode=search&amp;text={mq}&amp;z=17" title="Офис PARASAT Stroy Service на карте: {ADDRESS}" loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<figcaption class="drawing__cap"><span>БЦ Bayzak, офис 737</span><a class="link-arrow" href="https://yandex.kz/maps/?mode=search&amp;text={mq}" target="_blank" rel="noopener">Открыть в Яндекс Картах {icon('arrow')}</a></figcaption></figure></div></section>''' + lead_form()
    simple('kontakty', 'Контакты', 'Контакты PARASAT Stroy Service — телефон, WhatsApp, Алматы', 'Контакты PARASAT Stroy Service: телефон, WhatsApp, e-mail. Бесплатный выезд замерщика на коммерческий объект.',
           'Контакты', 'Позвоните, напишите в WhatsApp или оставьте заявку — замерщик приедет бесплатно.', kont, [ORG], actions=False)

    # vakansii
    jobs = ''.join(f'<div class="pro"><h3>{t}</h3><p>{d}</p><p style="margin-top:12px"><a class="link-arrow" href="{WA}?text={t}" target="_blank" rel="noopener">Откликнуться {icon("arrow")}</a></p></div>' for t, d in JOBS)
    vak = f'''<section class="section--tight"><div class="wrap pros">{jobs}</div></section>
<section class="section"><div class="wrap prose"><h2>Работа в PARASAT</h2><p>Вакансии строитель Алматы, работа отделочник Алматы, вакансии плиточник Алматы, работа электрик Алматы, работа сантехник Алматы и вакансии прораб Алматы. Коммерческие объекты, стабильная загрузка, оплата без задержек.</p></div></section>'''
    simple('vakansii', 'Вакансии', 'Вакансии: работа в строительной компании в Алматы | PARASAT', 'Вакансии PARASAT Stroy Service: прораб, плиточник, электрик, сантехник, маляр-штукатур.',
           'Вакансии', 'Ищем мастеров, которые работают аккуратно и любят ровные углы.', vak, actions=False)

    # blog
    cards = ''.join(f'<a class="post" href="{b["slug"]}.html"><div class="post__img" style="background:var(--paper);padding:16px">{drawing(b["drawing"])}</div><div class="post__meta">{b["date"]} · {b["read"]}</div><h3>{e(b["title"])}</h3><p>{e(b["desc"])}</p></a>' for b in BLOG)
    blog = f'''<section class="section--tight"><div class="wrap"><div class="posts">{cards}</div></div></section>
<section class="section"><div class="wrap prose"><h2>Блог о коммерческом ремонте</h2><p>Блог о коммерческом ремонте PARASAT: советы по ремонту офиса от прорабов и инженеров, статьи о ремонте помещений для бизнеса.</p></div></section>'''
    simple('blog', 'Блог', 'Блог о ремонте офисов и коммерческих помещений | PARASAT', 'Статьи о коммерческом ремонте в Алматы: цены, выбор подрядчика, ремонт кафе, ремонт офиса без остановки работы.',
           'Блог', 'Практические статьи для владельцев и арендаторов коммерческих помещений.', blog, actions=False)
    for b in BLOG:
        art = ''.join((f'<h2>{e(h)}</h2>' if h else '') + f'<p>{e(t)}</p>' for h, t in b['body'])
        cont = f'''<section class="section--tight"><div class="wrap split"><article class="prose"><p class="post__meta">{b['date']} · {b['read']} чтения</p>{art}<p><a class="btn" href="kalkulyator.html">Рассчитать ремонт {icon('arrow')}</a></p></article>
<aside><figure class="drawing" style="margin:0;position:sticky;top:110px">{drawing(b['drawing'])}<figcaption class="drawing__cap"><span>Иллюстрация</span><span>мм</span></figcaption></figure></aside></div></section>''' + lead_form()
        art_schema = {'@context': 'https://schema.org', '@type': 'Article', 'headline': b['title'], 'description': b['desc'], 'author': {'@type': 'Organization', 'name': BRAND}, 'publisher': {'@type': 'Organization', 'name': BRAND}}
        simple(b['slug'], b['title'][:40] + '…', b['title'] + ' | PARASAT', b['desc'], e(b['title']), e(b['desc']), cont, [art_schema], actions=False, parent=('blog', 'Блог'))

    # politika
    pol = '''<section class="section--tight"><div class="wrap prose">
<h2>1. Общие положения</h2><p>Настоящая политика определяет порядок обработки персональных данных пользователей сайта PARASAT Stroy Service в соответствии с Законом Республики Казахстан «О персональных данных и их защите».</p>
<h2>2. Какие данные мы получаем</h2><p>Имя, название компании, номер телефона и описание задачи, которые вы указываете в форме заявки или калькуляторе.</p>
<h2>3. Цели обработки</h2><p>Связь с вами для консультации, организации замера и подготовки сметы.</p>
<h2>4. Передача третьим лицам</h2><p>Мы не передаём персональные данные третьим лицам, кроме случаев, предусмотренных законодательством.</p>
<h2>5. Отзыв согласия</h2><p>Вы можете отозвать согласие на обработку данных, написав нам на e-mail, указанный в разделе «Контакты».</p>
<p><span class="placeholder-note">Проверьте текст с юристом и добавьте реквизиты компании</span></p></div></section>'''
    simple('politika', 'Политика конфиденциальности', 'Политика конфиденциальности — PARASAT Stroy Service', 'Политика обработки персональных данных пользователей сайта PARASAT Stroy Service.',
           'Политика конфиденциальности', 'Как мы обрабатываем и защищаем ваши данные.', pol, actions=False)

def build_sitemap_page():
    groups = [('Услуги', [(s, SV[s]['nav']) for _, ss in NAV_SERVICES for s in ss]),
              ('Компания', [('o-kompanii', 'О компании'), ('portfolio', 'Портфолио'), ('proekt-kafe', 'Проект: кафе'), ('etapy', 'Этапы работ'), ('garantii', 'Гарантии'), ('otzyvy', 'Отзывы'), ('vakansii', 'Вакансии'), ('kontakty', 'Контакты')]),
              ('Цены и расчёт', [('ceny', 'Цены'), ('kalkulyator', 'Калькулятор'), ('faq', 'Вопросы и ответы')]),
              ('Блог', [('blog', 'Все статьи')] + [(b['slug'], b['title']) for b in BLOG])]
    cont = '<section class="section--tight"><div class="wrap sitemap">' + ''.join(f'<section><h3>{g}</h3><ul>' + ''.join(f'<li><a href="{u(s)}">{e(t)}</a></li>' for s, t in items) + '</ul></section>' for g, items in groups) + '</div></section>'
    simple('karta-sayta', 'Карта сайта', 'Карта сайта — PARASAT Stroy Service', 'Все страницы сайта PARASAT Stroy Service.', 'Карта сайта', 'Все разделы и страницы.', cont, actions=False)
    # 404
    body = f'<section class="notfound"><div class="wrap"><div class="big">404</div><h1>Страница не найдена</h1><p class="lead" style="margin:0 auto 28px">Возможно, она переехала. Начните с главной или рассчитайте ремонт.</p><div class="page-head__actions" style="justify-content:center"><a class="btn" href="index.html">На главную</a><a class="btn btn--ghost" href="kalkulyator.html">Калькулятор</a></div></div></section>'
    doc = head('Страница не найдена — PARASAT', 'Страница не найдена.', '404') + header() + body + footer()
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(doc.replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"'))

def build_meta():
    urls = ''.join(f'<url><loc>{SITE}/{"" if s=="index" else p["url"]}</loc><changefreq>monthly</changefreq><priority>{"1.0" if s=="index" else "0.8" if s in SV else "0.6"}</priority></url>' for s, p in PAGES.items())
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    open(os.path.join(OUT, 'assets/img/favicon.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#fff"/><path d="M5 5h16v2H7v20H5z" fill="#ba8b46"/><path d="M9 9h15a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H13v7H9zM13 12v5h9v-5z" fill="#0e355a" fill-rule="evenodd"/></svg>')

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    build_home()
    for sv in SERVICES: build_service(sv)
    build_rest(); build_sitemap_page(); build_meta()
    print('pages:', len(PAGES) + 1)
