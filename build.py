"""Builds sofiakraptsak.fi from content below. Run: python3 build.py"""
import json, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(ROOT, 'assets.json')))
import hashlib
VER = hashlib.md5((open(os.path.join(ROOT, 'style.css'), 'rb').read() + open(os.path.join(ROOT, 'main.js'), 'rb').read())).hexdigest()[:8]
esc = html.escape

NAV = [('fintage', 'Fintage Store'), ('resella', 'Resella'), ('ai-photo', 'AI photo'),
       ('ai-video', 'AI video'), ('photographing', 'Photographing'), ('campaigns-map', 'Campaigns map')]

STICK = {'fintage': (784, 201, 560, 0), 'resella': (980, 110, 280, 0), 'ai-photo': (895, 130, 334, 0), 'ai-video': (820, 120, 520, 0), 'campaigns-map': (917, 170, 272, 0), 'photographing': (961, 151, 240, 0)}

PAGES = {
    'fintage': dict(title='Founder, 2020 to 2024', label='Young Company of the Year 2021', sticker='fintage',
        sw=560, top=40, p=[
        'My first brand. I started it at 14 and did all the marketing myself.',
        'I built the audience before the store: my recycling blog grew to 5,000 followers in its first year, so people were already waiting when we launched.',
        'I designed the logo, the packaging, the online store and the product photos, and ran the socials.',
        'I planned the opening of our store in Helsinki. Dozens of people queued outside on day one.',
        'Fintage was named Young Company of the Year 2021. It still runs under new founders, with the logo I designed.'],
        gallery='fintage', big='Built the audience first, then the store.'),
    'resella': dict(title='Co-founder and CEO', label='', sticker='resella', sw=130, top=0, p=[
        'I’m the co-founder and CEO, and I own the brand: visual identity, mascots, website and marketing.',
        'Before any marketing, we interviewed around 150 flea market owners, sellers and customers. That’s where our messages come from.',
        'I design the website and the marketing visuals in Figma, from social posts to sales materials.',
        'The story I tell: at 11 I sold jewellery at a flea market. Now I’m building the checkout for the same flea markets.'],
        big='Come see it at <a href="https://resella.fi">resella.fi</a>'),
    'ai-photo': dict(title='AI photo', label='', sticker='ai', sw=340, top=0, p=[
        'I create AI images for concepts, campaigns and social media.',
        'I adapt every image to the brand’s own style, so it fits next to real photos.',
        'It lets me test a campaign idea visually before anything is shot.',
        'Over the past year I’ve tried out different AI models for visual concepts. It started as a hobby.',
        'Now I know which model to use for which job, so the tokens go as far as possible and the result still looks good.'],
        gallery='ai', big='AI is a tool. The taste comes from me.'),
    'ai-video': dict(title='AI video', label='', sticker='car', sw=340, top=0, p=[
        'I make short AI videos for ads, social media and campaign concepts.',
        'Each clip is styled to fit the brand, next to real photos and footage.',
        'Short, simple and made to stop the scroll.'],
        videos=4, big='Moving pictures, made with AI.'),
    'campaigns-map': dict(title='Browse Nordic branding campaigns, all in one place', label='', sticker='map', sw=280, top=20, p=[
        'Nordic Campaign Atlas is a map of Nordic brand campaigns and the people who made them.',
        'I started it out of my own interest. Together the campaigns draw the big picture of what branding looks like here in the Nordics, and who the makers are.',
        'Still growing. Send me your favourite campaign.'],
        button=('Open the map →', 'atlas/#home'),
        big='Get inspired by the pioneers.'),
    'photographing': dict(title='Film photography', label='', sticker='film', sw=300, top=0, p=[
        'I’ve shot film for almost ten years, and my film camera is always ready to go.',
        'I’ve tested different film stocks and know which look fits which mood.',
        'For a brand, that means event photos and content that feel real, not staged.'],
        gallery='film', big='Shot on film.'),
    'contacts': dict(title='Contacts', label='Helsinki', sticker=None, p=[
        'Looking for someone to help with marketing, content or events?',
        'Or send me a message on Instagram or LinkedIn.'],
        button=('info@resella.fi', 'mailto:info@resella.fi'), big='Let’s make something.'),
}

ABOUT = dict(label=('Aalto → Resella', 'Instagram'), p=[
    'Hi! I’m Sofia, 21. I’ve been doing marketing since I was 14.',
    'It started with a recycling blog, my own blog about vintage clothes, that grew to 4,000 followers in its first year. When I opened my vintage store Fintage at 14, the audience was already there, so I never had to pay for marketing.',
    'With Fintage I did it all myself: the logo, the online store, the photos, the socials and the launch of our store in Helsinki. We were named Young Company of the Year 2021 (4H Foundation).',
    'Now I run the brand and marketing of my startup Resella: visual identity, mascots, website and content. I shoot on film, design in Figma and create AI visuals when a campaign needs more.',
    'What I’ve learned: people don’t follow brands, they follow stories. My job is to find the story and tell it simply.'],
    big='Want to make something together? Send me a message on Instagram.')


def head(title):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="Sofia Kraptsak: marketing, brands, film photography and AI visuals. Some stuff I made.">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={VER}">
</head>
<body>
'''


def topbar(active=None, nav=True):
    links = ''
    if nav:
        links = ''.join(
            f'<a class="pill{" on" if k == active else ""}" href="{k}.html">{esc(n)}</a>' for k, n in NAV)
    c = ' on' if active == 'contacts' else ''
    return f'''<header class="top">
  <a class="me" href="index.html"><img src="img/profile.jpg" alt="" width="44" height="44"><span>Sofia Kraptsak</span></a>
  <nav>{links}<a class="pill dark{c}" href="contacts.html">Contacts</a></nav>
</header>
'''


FOOT = f'''<footer class="foot"><span>© 2026 Sofia Kraptsak</span><span><a href="mailto:sofia.krap@gmail.com">sofia.krap@gmail.com</a> · <a href="tel:+358503233075">050 323 3075</a></span></footer>
<script src="main.js?v={VER}"></script>
</body>
</html>
'''


CAP = json.load(open('captions.json', encoding='utf-8'))


def bar(k, page=''):
    k = f'{page}:{k}' if f'{page}:{k}' in CAP else k
    if k not in CAP:
        return ''
    t, y = CAP[k]
    return f'<div class="bar"><span>{esc(t)}</span><span>{esc(y)}</span></div>'


def gallery(key):
    cols = []
    for col in A[key]:
        imgs = ''.join(
            f'<figure class="item"><img src="img/{n}" width="{w}" height="{h}" loading="lazy" alt="">{bar(n, key) if key != 'ai' else ''}</figure>' for n, w, h in col)
        cols.append(f'<div class="col">{imgs}</div>')
    return f'<section class="gallery">{"".join(cols)}</section>\n'


def videos(n):
    feat = ('<div class="feature promo-row"><figure><div class="vwrap"><video id="promo" src="video/promo.mp4" poster="video/promo.jpg" muted loop playsinline preload="metadata"></video>'
            '<button class="sound" id="sound" type="button" aria-pressed="false">'
            '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/>'
            '<path class="off" d="M16 9l5 6M21 9l-5 6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
            '<path class="on" d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
            '<span>Sound off</span></button>' + bar('video/promo.mp4') + '</div>'
            '<figcaption>Promo 1.0. AI video for Myrak.</figcaption></figure>'
            '<div class="promo-txt"><h2>AI ad for Myrak</h2><p>I made this ad for Myrak with the latest Seedance model.</p></div></div>')
    items = ''.join(
        f'<div class="item"><video src="video/v{i}.mp4" poster="video/v{i}.jpg" muted loop playsinline autoplay preload="metadata"></video>{bar(f"video/v{i}.mp4")}</div>'
        for i in range(1, n + 1))
    return f'<section class="videos">{feat}{items}</section>\n'


TW = {'fintage': 646, 'resella': 802}


def contacts(d):
    body = f'''<main>
<section class="panel rust contact">
  <div class="txt">
  <p>{esc(d["p"][0])}</p><p>Email: <a href="mailto:sofia.krap@gmail.com">sofia.krap@gmail.com</a></p><p>Phone: <a href="tel:+358503233075">050 323 3075</a></p></div>
  <img class="dots" src="img/s/disco-dots.png" width="900" height="909" alt="">
</section>
<section class="bigline"><p>{d["big"]}</p></section>
</main>
'''
    return head('Contacts · Sofia Kraptsak') + topbar('contacts') + body + FOOT


def page(key, d):
    if key == 'contacts':
        return contacts(d)
    s = ''
    if d.get('sticker'):
        p, w, h = A['stickers'][d['sticker']]
        x, y, sw, rot = STICK[key]
        s = f'<img class="sticker" src="img/{p}" width="{w}" height="{h}" alt="" style="--x:{x}px;--y:{y}px;--w:{sw}px;--r:{rot}deg">'
    label = f'<span class="label">{esc(d["label"])}</span>' if d.get('label') else ''
    btn = ''
    if d.get('button'):
        t, u = d['button']
        btn = f'<a class="pill dark big" href="{u}">{esc(t)}</a>'
    paras = ''.join(f'<p>{esc(x)}</p>' for x in d['p'])
    body = f'''<main>
<section class="panel" style="--tw:{TW.get(key, 560)}px">
  <div class="txt"><h1>{esc(d["title"])}</h1>{paras}{btn}</div>
  <div class="side">{label}{s}</div>
</section>
'''
    if d.get('gallery'):
        body += gallery(d['gallery'])
    if d.get('videos'):
        body += videos(d['videos'])
    body += f'<section class="bigline"><p>{d["big"]}</p></section>\n</main>\n'
    name = dict(NAV).get(key, 'Contacts')
    return head(f'{name} · Sofia Kraptsak') + topbar(key) + body + FOOT


def about():
    paras = ''.join(f'<p>{esc(x)}</p>' for x in ABOUT['p'])
    l1, l2 = ABOUT['label']
    body = f'''<main>
<section class="panel rust">
  <img class="portrait" src="img/profile.jpg" alt="Sofia Kraptsak">
  <div class="txt">{paras}</div>
</section>
</main>
'''
    return head('About · Sofia Kraptsak') + topbar(None, nav=False) + body + FOOT


def home():
    pills = ''.join(f'<a class="pill dark" href="{k}.html">{esc(n)}</a>' for k, n in NAV)
    body = f'''<main class="home">
<section class="hero">
  <h1>stuff i made</h1>
  <div class="row">{pills}</div>
  <p class="sub" id="toastText">Butter the toast for a snack. Drag the knife onto it.</p>
  <img class="toast" id="toast" src="img/toast.png" alt="Toast" draggable="false">
  <img class="knife" id="knife" src="img/knife.png" alt="Butter knife, drag me" draggable="false">
</section>
</main>
'''
    return head('Sofia Kraptsak') + topbar(None, nav=False) + body + FOOT


def build():
    files = {'index.html': home(), 'about.html': about()}
    for k, d in PAGES.items():
        files[f'{k}.html'] = page(k, d)
    for f, c in files.items():
        open(os.path.join(ROOT, f), 'w').write(c)
    print('built', len(files), 'pages')


if __name__ == '__main__':
    build()
