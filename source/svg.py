# -*- coding: utf-8 -*-
"""Authored line icons and dimensioned technical drawings (brand green + gold)."""

G = '#0e355a'; AU = '#ba8b46'; L = '#9fb0c4'

ICONS = {
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3.5 6l8.5 7 8.5-7"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'check': '<path d="M4 12.5l5 5L20 6.5"/>',
 'star': '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.8z" fill="currentColor" stroke="none"/>',
 'flat': '<path d="M4 20V5h16v15M4 12h7v8M11 5v4M15 12h5"/><path d="M2 20h20"/>',
 'key': '<circle cx="8" cy="14" r="4"/><path d="M11 11l8-8M16 6l2 2M14 8l2 2"/>',
 'roller': '<rect x="3" y="3" width="15" height="6" rx="1"/><path d="M18 6h3v6h-9v3"/><rect x="10.5" y="15" width="3" height="6" rx=".5"/>',
 'hammer': '<path d="M14 6l4 4-2 2-4-4zM12 8L4 16l3 3 8-8"/><path d="M13 4l2-1 5 5-1 2"/>',
 'compass': '<circle cx="12" cy="4.5" r="1.5"/><path d="M11.3 6L6 21M12.7 6L18 21M8 15h8"/>',
 'building': '<path d="M5 21V4h9v17M14 9h5v12"/><path d="M8 8h3M8 12h3M8 16h3M16.5 13h0M16.5 17h0"/><path d="M3 21h18"/>',
 'house': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 'office': '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 9h18M9 9v11M15 9v11"/>',
 'cup': '<path d="M4 8h13v5a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17M8 3v2M12 3v2"/><path d="M3 21h16"/>',
 'bath': '<path d="M3 12h18v2a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5z"/><path d="M6 12V6a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2"/>',
 'kitchen': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M4 10h16M8 6h0M12 6h0M8 14v3"/><circle cx="8" cy="6" r=".8"/><circle cx="12" cy="6" r=".8"/>',
 'trowel': '<path d="M3 15l9-9 6 6-9 9z"/><path d="M15 9l5-5"/>',
 'brush': '<path d="M18 3l3 3-9 9-3-3z"/><path d="M9 12c-3 0-5 2-5 5 0 1-1 2-2 2 2 2 6 2 8 0 2-2 2-4 2-4"/>',
 'bolt': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 'pipe': '<path d="M3 7h8a3 3 0 0 1 3 3v11M3 11h6v10"/><path d="M14 21h4M10 21H2"/>',
 'ruler': '<rect x="2" y="8" width="20" height="8" rx="1"/><path d="M6 8v3M10 8v4M14 8v3M18 8v4"/>',
 'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 'doc': '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h7"/>',
 'camera': '<rect x="3" y="7" width="18" height="13" rx="1.5"/><path d="M8 7l2-3h4l2 3"/><circle cx="12" cy="13.5" r="3.5"/>',
 'level': '<rect x="2" y="9" width="20" height="6" rx="1"/><rect x="9.5" y="10.5" width="5" height="3" rx="1.5"/><path d="M12 10.5v3"/>',
 'wallet': '<rect x="3" y="6" width="18" height="14" rx="1.5"/><path d="M3 10h18M16 15h2"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 5a3 3 0 0 1 0 6M18 14a5 5 0 0 1 3.5 5"/>',
 'drag': '<path d="M9 7l-5 5 5 5M15 7l5 5-5 5"/>',
 'wa': '<path d="M4 20l1.2-3.6A8 8 0 1 1 8 19.2z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 0 1-2-2l.8-1-1-2z" fill="currentColor" stroke="none"/>',
 'ig': '<rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r=".8" fill="currentColor"/>',
 'tg': '<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/><path d="M9 13l9-7"/>',
 'shop': '<path d="M3 9l1.5-5h15L21 9"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 11v10h14V11M10 21v-5h4v5"/>',
 'box': '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5l9 4.5 9-4.5M12 12v9"/>',
 'fan': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="1.5"/><path d="M12 10.5c0-3 1-5 3-5s2 3-1.5 5.5M13.5 12.5c3 1 4 3 3 4.5s-3.5 0-4-3.5M10.6 12.7c-2.5 2-4.6 2-5.3.3s2-2.6 5.2-1.7"/>',
 'play': '<path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/>',
 'chev': '<path d="M6 9l6 6 6-6"/>',
}

def icon(name, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')

# ---------------- drawings ----------------
def _dimh(x1, x2, y, label, up=True):
    t = y - 8 if up else y + 16
    return (f'<g stroke="{AU}" stroke-width="1"><line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"/>'
            f'<line x1="{x1}" y1="{y-6}" x2="{x1}" y2="{y+6}"/><line x1="{x2}" y1="{y-6}" x2="{x2}" y2="{y+6}"/>'
            f'<line x1="{x1-4}" y1="{y+4}" x2="{x1+4}" y2="{y-4}"/><line x1="{x2-4}" y1="{y+4}" x2="{x2+4}" y2="{y-4}"/></g>'
            f'<text x="{(x1+x2)/2}" y="{t}" fill="{AU}" font-family="JetBrains Mono,monospace" font-size="12" text-anchor="middle">{label}</text>')

def _dimv(y1, y2, x, label):
    cy = (y1 + y2) / 2
    return (f'<g stroke="{AU}" stroke-width="1"><line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/>'
            f'<line x1="{x-6}" y1="{y1}" x2="{x+6}" y2="{y1}"/><line x1="{x-6}" y1="{y2}" x2="{x+6}" y2="{y2}"/>'
            f'<line x1="{x-4}" y1="{y1+4}" x2="{x+4}" y2="{y1-4}"/><line x1="{x-4}" y1="{y2+4}" x2="{x+4}" y2="{y2-4}"/></g>'
            f'<text x="{x-10}" y="{cy}" fill="{AU}" font-family="JetBrains Mono,monospace" font-size="12" text-anchor="middle" transform="rotate(-90 {x-10} {cy})">{label}</text>')

def _label(x, y, t, size=12, color=G):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Onest,sans-serif" font-size="{size}" text-anchor="middle">{t}</text>'

def _door(x, y, r, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})" stroke="{G}" fill="none" stroke-width="1">'
            f'<line x1="0" y1="0" x2="{r}" y2="0" stroke-width="2"/><path d="M{r} 0 A{r} {r} 0 0 1 0 {r}" stroke-dasharray="3 3"/></g>')

def _wrap(inner, w=560, h=400, title='Чертёж'):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="6" stroke="{G}" stroke-width="1.2"/></pattern></defs>{inner}</svg>')

def _walls(rects, thick=8):
    out = ''
    for (x, y, w, h) in rects:
        out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{G}" stroke-width="{thick}"/>'
    return out

def plan2():
    s = _walls([(60, 50, 440, 290)])
    s += f'<line x1="280" y1="50" x2="280" y2="230" stroke="{G}" stroke-width="5"/>'
    s += f'<line x1="60" y1="230" x2="420" y2="230" stroke="{G}" stroke-width="5"/>'
    s += f'<line x1="420" y1="230" x2="420" y2="340" stroke="{G}" stroke-width="5"/>'
    s += f'<rect x="430" y="250" width="60" height="80" fill="none" stroke="{L}"/><circle cx="460" cy="280" r="14" fill="none" stroke="{L}"/>'
    s += _door(240, 230, 34, 180) + _door(300, 230, 34, -90) + _door(420, 300, 30, 90)
    s += _label(170, 145, 'Кабинет · 15,8 м²') + _label(390, 145, 'Переговорная · 18,4 м²') + _label(240, 290, 'Ресепшн · зона ожидания') + _label(458, 228, 'С/у', 11)
    s += _dimh(60, 500, 26, '8 800') + _dimv(50, 340, 34, '5 800') + _dimh(60, 280, 368, '4 400', up=False) + _dimh(280, 500, 368, '4 400', up=False)
    return _wrap(s, title='План помещения под арендатора с размерами')

def plan3():
    s = _walls([(50, 50, 460, 300)])
    for x1, y1, x2, y2 in [(210, 50, 210, 210), (360, 50, 360, 210), (50, 210, 510, 210), (300, 210, 300, 350)]:
        s += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{G}" stroke-width="5"/>'
    s += f'<rect x="60" y="300" width="160" height="36" fill="url(#hatch)" opacity=".35"/>'
    s += _door(170, 210, 32, 180) + _door(320, 210, 32, -90) + _door(460, 210, 32, 180)
    s += _label(130, 135, 'Кабинет') + _label(285, 135, 'Переговорная') + _label(435, 135, 'Кабинет') + _label(175, 285, 'Open space · 31 м²') + _label(405, 285, 'Холл · с/у')
    s += _dimh(50, 510, 26, '9 200') + _dimv(50, 350, 26, '6 000') + _dimh(50, 210, 378, '3 200', up=False) + _dimh(210, 360, 378, '3 000', up=False) + _dimh(360, 510, 378, '3 000', up=False)
    return _wrap(s, title='План офиса: кабинеты и open space')

def wall():
    s = ''
    layers = [(70, 70, '#e5ebf2', 'Бетон / кирпич'), (140, 26, '#f2e9da', 'Штукатурка 20 мм'), (166, 10, '#fff', 'Шпатлёвка 2 мм'), (176, 6, AU, 'Краска 2 слоя')]
    for x, w, c, t in layers:
        s += f'<rect x="{x}" y="50" width="{w}" height="300" fill="{c}" stroke="{G}" stroke-width="1"/>'
    s += f'<rect x="70" y="50" width="70" height="300" fill="url(#hatch)" opacity=".25"/>'
    ys = [90, 150, 210, 270]
    for (x, w, c, t), y in zip(layers, ys):
        s += f'<line x1="{x+w/2}" y1="{y}" x2="300" y2="{y}" stroke="{L}"/><circle cx="{x+w/2}" cy="{y}" r="3" fill="{AU}"/>'
        s += f'<text x="310" y="{y+4}" fill="{G}" font-family="Onest,sans-serif" font-size="14">{t}</text>'
    s += _dimh(140, 182, 30, '28') + _dimv(50, 350, 46, '2 700')
    s += f'<line x1="200" y1="50" x2="200" y2="350" stroke="{AU}" stroke-dasharray="4 4"/><text x="206" y="345" fill="{AU}" font-family="JetBrains Mono,monospace" font-size="11">отклонение ≤ 2 мм / 2 м</text>'
    return _wrap(s, title='Разрез стены: слои отделки')

def section():
    s = f'<rect x="40" y="300" width="480" height="40" fill="url(#hatch)" stroke="{G}"/>'
    s += f'<rect x="40" y="250" width="480" height="50" fill="#f2e9da" stroke="{G}"/><rect x="40" y="238" width="480" height="12" fill="#e5ebf2" stroke="{G}"/><rect x="40" y="232" width="480" height="6" fill="{AU}"/>'
    for i, (y, t) in enumerate([(320, 'Плита перекрытия'), (275, 'Стяжка 50 мм'), (244, 'Тёплый пол'), (235, 'Покрытие')]):
        s += f'<line x1="520" y1="{y}" x2="540" y2="{y}" stroke="{L}"/>'
    s += _label(140, 325, 'Плита перекрытия', 12) + _label(140, 280, 'Стяжка 50 мм', 12) + _label(380, 225, 'Тёплый пол + керамогранит', 12)
    s += f'<rect x="40" y="40" width="20" height="192" fill="url(#hatch)" stroke="{G}"/><rect x="500" y="40" width="20" height="192" fill="url(#hatch)" stroke="{G}"/>'
    s += f'<path d="M100 120h80v40h-80z" fill="none" stroke="{G}"/><text x="140" y="145" text-anchor="middle" font-family="JetBrains Mono" font-size="11" fill="{G}">щит</text>'
    s += f'<path d="M180 140 C 260 140 260 200 340 200 L 440 200" fill="none" stroke="{AU}" stroke-width="1.5" stroke-dasharray="6 4"/>'
    s += _dimv(40, 232, 24, '2 750') + _dimh(60, 500, 20, '5 200')
    return _wrap(s, title='Разрез помещения: стяжка, тёплый пол, проводка')

def house():
    s = f'<path d="M90 170 L280 60 L470 170" fill="none" stroke="{G}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<rect x="110" y="170" width="340" height="170" fill="none" stroke="{G}" stroke-width="6"/>'
    s += f'<rect x="150" y="210" width="70" height="60" fill="none" stroke="{G}" stroke-width="2"/><line x1="185" y1="210" x2="185" y2="270" stroke="{G}"/>'
    s += f'<rect x="340" y="210" width="70" height="60" fill="none" stroke="{G}" stroke-width="2"/><line x1="375" y1="210" x2="375" y2="270" stroke="{G}"/>'
    s += f'<rect x="250" y="230" width="60" height="110" fill="none" stroke="{G}" stroke-width="2"/>'
    s += f'<rect x="80" y="340" width="400" height="22" fill="url(#hatch)" stroke="{G}"/>'
    s += _dimh(110, 450, 388, '12 000', up=False) + _dimv(60, 340, 60, '7 400') + _label(280, 130, 'Фасад · вид спереди', 12, AU)
    return _wrap(s, title='Фасад частного дома с размерами')

def office():
    s = _walls([(40, 50, 480, 300)])
    s += f'<path d="M340 50v130h180" fill="none" stroke="{AU}" stroke-width="3" stroke-dasharray="1 0"/>'
    for i in range(4):
        for j in range(3):
            x, y = 70 + i * 62, 90 + j * 80
            s += f'<rect x="{x}" y="{y}" width="44" height="26" fill="none" stroke="{L}"/><circle cx="{x+22}" cy="{y+38}" r="7" fill="none" stroke="{L}"/>'
    s += f'<rect x="380" y="90" width="110" height="50" rx="25" fill="none" stroke="{G}"/>'
    s += _label(435, 165, 'Переговорная', 12) + _label(180, 80, 'Open space · 24 места', 12) + _label(430, 280, 'Ресепшн', 12)
    s += _dimh(40, 520, 26, '12 000') + _dimv(50, 350, 22, '7 500')
    return _wrap(s, title='План офиса open space')

def cafe():
    s = _walls([(40, 50, 480, 300)])
    s += f'<rect x="380" y="70" width="40" height="190" fill="#e5ebf2" stroke="{G}"/><text x="400" y="170" fill="{G}" font-family="Onest" font-size="12" text-anchor="middle" transform="rotate(-90 400 170)">Барная стойка</text>'
    s += f'<rect x="290" y="150" width="26" height="26" fill="url(#hatch)" stroke="{G}"/>'
    for (x, y) in [(90, 110), (180, 110), (90, 210), (180, 210), (90, 300), (220, 300)]:
        s += f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{G}"/><circle cx="{x-30}" cy="{y}" r="7" fill="none" stroke="{L}"/><circle cx="{x+30}" cy="{y}" r="7" fill="none" stroke="{L}"/>'
    s += f'<rect x="44" y="60" width="14" height="280" fill="#f2e9da" stroke="{AU}"/>'
    s += _label(250, 75, 'Зал · витражи по фасаду', 12) + _label(470, 300, 'Кухня', 12) + _label(303, 196, 'колонна', 10)
    s += _dimh(40, 520, 26, '14 600') + _dimv(50, 350, 22, '9 200')
    return _wrap(s, title='План кафе: зал, бар, колонна')

def bath():
    s = _walls([(130, 50, 300, 300)])
    s += f'<rect x="140" y="60" width="160" height="80" rx="30" fill="none" stroke="{G}" stroke-width="2"/>'
    s += f'<rect x="340" y="60" width="80" height="80" fill="none" stroke="{G}"/><path d="M340 140 L420 60" stroke="{L}"/><circle cx="380" cy="100" r="5" fill="none" stroke="{G}"/>'
    s += f'<rect x="140" y="250" width="40" height="60" rx="18" fill="none" stroke="{G}"/><rect x="330" y="260" width="90" height="80" fill="none" stroke="{G}"/><circle cx="375" cy="300" r="20" fill="none" stroke="{G}"/>'
    for i in range(0, 300, 30):
        s += f'<line x1="{130+i}" y1="50" x2="{130+i}" y2="350" stroke="{L}" stroke-width=".5" opacity=".6"/><line x1="130" y1="{50+i}" x2="430" y2="{50+i}" stroke="{L}" stroke-width=".5" opacity=".6"/>'
    s += _door(240, 350, 40, -90)
    s += _dimh(130, 430, 26, '2 400') + _dimv(50, 350, 106, '2 400') + _label(220, 210, 'Раскладка 600×600', 12, AU)
    return _wrap(s, title='План санузла с раскладкой плитки')

def kitchen():
    s = f'<line x1="40" y1="330" x2="520" y2="330" stroke="{G}" stroke-width="4"/>'
    s += f'<rect x="60" y="210" width="400" height="120" fill="none" stroke="{G}" stroke-width="2"/>'
    for x in [60, 160, 260, 360]:
        s += f'<rect x="{x}" y="230" width="100" height="100" fill="none" stroke="{L}"/>'
    s += f'<rect x="60" y="60" width="400" height="90" fill="none" stroke="{G}" stroke-width="2"/>'
    s += f'<rect x="60" y="150" width="400" height="60" fill="#f2e9da" stroke="{AU}"/>'
    for x in [120, 300, 380]:
        s += f'<rect x="{x}" y="170" width="14" height="14" rx="2" fill="#fff" stroke="{G}"/>'
    s += f'<rect x="170" y="60" width="90" height="90" fill="none" stroke="{G}"/><text x="215" y="110" fill="{G}" font-family="Onest" font-size="11" text-anchor="middle">вытяжка</text>'
    s += _label(260, 196, 'Фартук · плитка', 12, AU)
    s += _dimh(60, 460, 30, '3 200') + _dimv(150, 210, 486, '600') + _dimv(210, 330, 486, '900')
    return _wrap(s, title='Развёртка кухни: гарнитур, фартук, розетки')

def elec():
    s = _walls([(50, 50, 460, 300)])
    s += f'<line x1="280" y1="50" x2="280" y2="350" stroke="{G}" stroke-width="5"/>'
    s += f'<rect x="60" y="60" width="40" height="30" fill="#fff" stroke="{G}" stroke-width="2"/><text x="80" y="80" fill="{G}" font-family="JetBrains Mono" font-size="10" text-anchor="middle">ЩР</text>'
    pts = [(160, 60), (240, 200), (60, 260), (330, 60), (470, 180), (400, 340), (180, 340)]
    for (x, y) in pts:
        s += f'<path d="M100 75 L{x} 75 L{x} {y}" fill="none" stroke="{AU}" stroke-width="1.2" stroke-dasharray="5 3"/>'
        s += f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{G}" stroke-width="1.5"/><line x1="{x-4}" y1="{y}" x2="{x+4}" y2="{y}" stroke="{G}"/>'
    s += f'<circle cx="165" cy="200" r="14" fill="none" stroke="{G}"/><path d="M155 190l20 20M175 190l-20 20" stroke="{G}"/>'
    s += f'<circle cx="395" cy="200" r="14" fill="none" stroke="{G}"/><path d="M385 190l20 20M405 190l-20 20" stroke="{G}"/>'
    s += _dimh(50, 510, 26, '9 000') + _dimv(50, 350, 26, '6 000') + _label(395, 240, 'Группа освещения', 11, AU)
    return _wrap(s, title='Схема разводки электрики')

def mapd():
    pts = {'Алматы': (300, 250, 10), 'Талгар': (395, 205, 6), 'Есик': (470, 225, 5), 'Каскелен': (190, 250, 6), 'Узынагаш': (110, 285, 5),
           'Боралдай': (270, 200, 5), 'Отеген батыр': (330, 180, 5), 'Конаев': (380, 70, 6), 'Шамалган': (150, 225, 4), 'Иргели': (240, 270, 4)}
    s = f'<path d="M40 330 C 140 310 220 320 300 300 S 460 300 520 320" fill="none" stroke="{L}" stroke-dasharray="2 6"/>'
    s += f'<path d="M40 350 L 120 300 L 180 330 L 250 290 L 320 320 L 400 280 L 470 310 L 520 290" fill="none" stroke="{L}"/>'
    s += f'<text x="480" y="345" fill="{L}" font-family="Onest" font-size="11">Заилийский Алатау</text>'
    for name, (x, y, r) in pts.items():
        if name != 'Алматы':
            s += f'<line x1="300" y1="250" x2="{x}" y2="{y}" stroke="{AU}" stroke-width="1" stroke-dasharray="3 4"/>'
    for name, (x, y, r) in pts.items():
        fill = G if name == 'Алматы' else '#fff'
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{G}" stroke-width="2"/>'
        s += f'<text x="{x}" y="{y-r-7}" fill="{G}" font-family="Onest" font-size="{14 if name=="Алматы" else 12}" font-weight="{600 if name=="Алматы" else 400}" text-anchor="middle">{name}</text>'
    s += _dimh(300, 470, 380, '≈ 70 км', up=True)
    return _wrap(s, title='Схема выезда: Алматы и Алматинская область')

def shop():
    s = _walls([(40, 60, 480, 280)])
    s += f'<rect x="44" y="64" width="472" height="14" fill="#f2e9da" stroke="{AU}"/>'
    for y in (130, 200, 270):
        s += f'<rect x="120" y="{y}" width="220" height="24" fill="none" stroke="{G}"/>'
    s += f'<rect x="60" y="100" width="18" height="220" fill="none" stroke="{G}"/><rect x="400" y="230" width="90" height="40" fill="#e5ebf2" stroke="{G}"/>'
    s += f'<rect x="440" y="100" width="70" height="90" fill="none" stroke="{L}"/>'
    s += _label(230, 112, 'Торговый зал · стеллажи', 12) + _label(445, 290, 'Касса', 12) + _label(475, 210, 'Склад', 11) + _label(280, 54, 'Витрина', 11, AU)
    s += _dimh(40, 520, 24, '15 000') + _dimv(60, 340, 22, '8 400')
    return _wrap(s, title='План магазина: зал, витрина, касса')

def salon():
    s = _walls([(40, 50, 480, 300)])
    for x in (90, 170, 250, 330):
        s += f'<rect x="{x}" y="70" width="50" height="16" fill="#e5ebf2" stroke="{G}"/><circle cx="{x+25}" cy="120" r="18" fill="none" stroke="{G}"/>'
    s += f'<line x1="400" y1="50" x2="400" y2="350" stroke="{G}" stroke-width="5"/>'
    for y in (230, 280):
        s += f'<rect x="80" y="{y}" width="60" height="30" rx="12" fill="none" stroke="{L}"/>'
    s += f'<rect x="250" y="250" width="110" height="40" fill="none" stroke="{G}"/>'
    s += _label(210, 170, 'Зона кресел · мойки у каждого', 12) + _label(110, 330, 'Мойки', 11) + _label(305, 316, 'Ресепшн', 12) + _label(460, 200, 'Кабинет', 12)
    s += _dimh(40, 520, 26, '12 000') + _dimv(50, 350, 22, '7 000')
    return _wrap(s, title='План салона красоты')

def clinic():
    s = _walls([(40, 50, 480, 300)])
    for x in (160, 280, 400):
        s += f'<line x1="{x}" y1="50" x2="{x}" y2="170" stroke="{G}" stroke-width="5"/><line x1="{x}" y1="230" x2="{x}" y2="350" stroke="{G}" stroke-width="5"/>'
    s += f'<line x1="40" y1="170" x2="520" y2="170" stroke="{G}" stroke-width="3"/><line x1="40" y1="230" x2="520" y2="230" stroke="{G}" stroke-width="3"/>'
    s += _door(120, 170, 28, 180) + _door(240, 170, 28, 180) + _door(360, 170, 28, 180) + _door(200, 230, 28, -90)
    s += _label(100, 115, 'Кабинет 1') + _label(220, 115, 'Кабинет 2') + _label(340, 115, 'Процедурная') + _label(460, 115, 'С/у · МГН', 11)
    s += _label(280, 205, 'Коридор · ширина 1 800', 12, AU) + _label(160, 295, 'Ожидание') + _label(400, 295, 'Ресепшн')
    s += _dimh(40, 520, 26, '16 000') + _dimv(50, 350, 22, '9 000')
    return _wrap(s, title='План медицинского центра')

def hotel():
    s = _walls([(40, 70, 480, 260)])
    s += f'<line x1="40" y1="180" x2="520" y2="180" stroke="{G}" stroke-width="3"/><line x1="40" y1="220" x2="520" y2="220" stroke="{G}" stroke-width="3"/>'
    for x in (160, 280, 400):
        s += f'<line x1="{x}" y1="70" x2="{x}" y2="180" stroke="{G}" stroke-width="5"/><line x1="{x}" y1="220" x2="{x}" y2="330" stroke="{G}" stroke-width="5"/>'
    for i, x in enumerate((40, 160, 280, 400)):
        s += f'<rect x="{x+12}" y="82" width="40" height="30" fill="none" stroke="{L}"/>' + _label(x+60, 150, f'Номер {101+i}', 11)
        s += f'<rect x="{x+12}" y="288" width="40" height="30" fill="none" stroke="{L}"/>' + _label(x+60, 260, f'Номер {105+i}', 11)
    s += _label(280, 205, 'Коридор этажа', 12, AU)
    s += _dimh(40, 520, 46, '24 000') + _dimv(70, 330, 22, '13 000')
    return _wrap(s, title='План этажа гостиницы')

def warehouse():
    s = _walls([(40, 50, 480, 300)])
    for y in (90, 150, 210):
        s += f'<rect x="70" y="{y}" width="300" height="26" fill="url(#hatch)" opacity=".35" stroke="{G}"/>'
    s += f'<rect x="400" y="60" width="110" height="90" fill="none" stroke="{G}"/><rect x="40" y="300" width="120" height="50" fill="#f2e9da" stroke="{AU}"/><rect x="200" y="300" width="120" height="50" fill="#f2e9da" stroke="{AU}"/>'
    s += _label(220, 270, 'Стеллажная зона · проезд 3 500', 12) + _label(455, 110, 'Офис склада', 11) + _label(100, 330, 'Ворота 1', 11, AU) + _label(260, 330, 'Ворота 2', 11, AU)
    s += f'<rect x="400" y="200" width="110" height="90" fill="none" stroke="{L}" stroke-dasharray="4 4"/>' + _label(455, 250, 'Приёмка', 11)
    s += _dimh(40, 520, 26, '36 000') + _dimv(50, 350, 22, '18 000')
    return _wrap(s, title='План склада: стеллажи, ворота, приёмка')

def vent():
    s = _walls([(40, 50, 480, 300)])
    s += f'<path d="M60 90 H460 V320" fill="none" stroke="{G}" stroke-width="14" opacity=".18"/><path d="M60 90 H460 V320" fill="none" stroke="{G}" stroke-width="2"/>'
    s += f'<path d="M60 140 H400 V320" fill="none" stroke="{AU}" stroke-width="10" opacity=".25"/><path d="M60 140 H400 V320" fill="none" stroke="{AU}" stroke-width="2" stroke-dasharray="6 4"/>'
    for x in (140, 240, 340):
        s += f'<rect x="{x-14}" y="76" width="28" height="28" fill="#fff" stroke="{G}"/><path d="M{x-8} {x and 90} h16" stroke="{G}"/>'
        s += f'<rect x="{x-12}" y="128" width="24" height="24" fill="#fff" stroke="{AU}"/>'
    s += f'<rect x="420" y="280" width="80" height="50" fill="#e5ebf2" stroke="{G}"/>'
    s += _label(200, 200, 'Приток', 12, G) + _label(200, 222, 'Вытяжка', 12, AU) + _label(460, 270, 'Установка', 11)
    s += _dimh(40, 520, 26, '14 000') + _dimv(50, 350, 22, '9 000')
    return _wrap(s, title='Схема вентиляции: приток и вытяжка')

DRAWINGS = {'plan2': plan2, 'plan3': plan3, 'wall': wall, 'section': section, 'house': house, 'office': office,
            'cafe': cafe, 'bath': bath, 'kitchen': kitchen, 'elec': elec, 'map': mapd,
            'shop': shop, 'salon': salon, 'clinic': clinic, 'hotel': hotel, 'warehouse': warehouse, 'vent': vent}

def drawing(name):
    return DRAWINGS[name]()
