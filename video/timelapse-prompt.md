# Тайм-лапс ремонта кафе: промпт для Higgsfield Seedance 2.5

## Настройки генерации
- Режим: image-to-video с первым и последним кадром.
  - Первый кадр: `site/assets/img/cafe-before.jpg` (бетонная коробка).
  - Последний кадр: `site/assets/img/cafe-after.jpg` (готовое кафе).
- Длительность: 10 секунд. Формат: 3:2 или 16:9 (исходники 1536×1024). Разрешение: 1080p. 24 кадра в секунду.
- Камера: неподвижная, на штативе. Ракурс не меняется весь ролик: так видео стыкуется с фото на сайте.
- Звук: без звука (на сайте видео играет без звука).

## Промпт (английский: модель понимает его точнее)

```
Static locked-off tripod shot, construction time-lapse inside an empty commercial space that becomes a cozy specialty cafe. The camera never moves, same framing as the first frame from start to finish.

0–2 s: bare concrete shell, raw concrete walls and ceiling, tall industrial windows on the left, arched niche in the back wall. Daylight sweeps fast across the floor as days pass. Small blurred figures of workers in green overalls appear and vanish in fast motion, scaffolding pops up.

2–4 s: rough works in hyper-lapse: electrical cables run along the ceiling, ventilation ducts are installed, plaster is applied to walls, a fresh screed spreads across the floor. Workers move as streaks of motion blur, tools and materials flicker in and out.

4–7 s: finishing works: warm beige plaster covers the walls, wooden flooring is laid plank by plank in a sweeping wave, the round column gets clad in vertical dark wood slats, green glazed tiles cover the curved bar counter, pendant globe lamps drop from the ceiling.

7–9 s: furnishing: a long upholstered banquette appears along the windows, round tables and chairs slide into place, potted olive trees, a coffee machine and shelves on the back bar. The scaffolding and dust disappear, floor is cleaned to a soft shine.

9–10 s: time slows to real speed. Workers are gone. Pendant lamps switch on with a warm glow, afternoon sunlight streams through the windows. The finished cafe settles into a calm, spotless, inviting final frame that matches the last frame exactly.

Photorealistic, architectural interior photography, natural light, warm color grading, sharp details, smooth continuous transformation, real construction sequence, no cuts.
```

## Негативный промпт
```
camera movement, zoom, pan, shaky camera, cuts, scene change, text, logos, watermark, faces in close-up, distorted people, morphing walls, melting furniture, flickering geometry, cartoon, CGI look, oversaturated colors, fisheye
```

## Если модель меняет ракурс или «плавит» интерьер
1. Уберите людей: замените фразы про рабочих на `no people visible, only materials and structures appear in fast motion`.
2. Разбейте ролик на два по 5 секунд: «бетон → черновые работы» и «черновые → готовое кафе». Возьмите средний кадр из первого ролика как первый кадр второго.
3. Добавьте в начало промпта: `the architecture, windows and arch stay exactly in place`.

## Как это встанет на сайт
Видео заменит фото «до» в первом блоке главной. Сначала тайм-лапс один раз проигрывается без звука, а на последнем кадре его сменяет обычный слайдер «до/после» с бегунком. Пользователи, у которых в системе отключена анимация, сразу увидят слайдер. Ролик сожму в MP4 и WebM (примерно 1–2 МБ), поставлю постер из первого кадра и буду загружать его только когда блок виден на экране.
