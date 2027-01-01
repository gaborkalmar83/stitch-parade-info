"""Builds the Stitch Parade info site into this folder. Run: python -I build.py
Screenshots: img/shot-1.jpg .. shot-4.jpg, og-image.jpg, favicon.png, apple-touch-icon.png are made by make_images.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pages_legal import CSS, DELETE, PRIVACY

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = 'com.kalmarium.stitchparade'
PLAY = f'https://play.google.com/store/apps/details?id={PKG}'
BASE = 'https://stitchparade.kalmarium.com'
LIVE = os.environ.get('SP_LIVE') == '1'  # set when the app is published

EXTRA_CSS = """
  .hero { text-align:center; padding:8px 0 4px; }
  .hero p { max-width:560px; margin:8px auto; }
  .badge { display:inline-block; margin:14px 0 6px; padding:13px 26px; border-radius:14px; background:var(--teal); color:#fff; font-weight:800; text-decoration:none; }
  .badge.soon { background:var(--muted); }
  .shots { display:flex; gap:12px; overflow-x:auto; padding:10px 2px 16px; scroll-snap-type:x mandatory; }
  .shots img { height:420px; width:auto; border-radius:18px; border:3px solid var(--line); scroll-snap-align:center; flex:0 0 auto; }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:12px; margin-top:10px; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:16px; padding:14px 16px; }
  .card h3 { margin:0 0 4px; font-size:1.02rem; }
  .card p { margin:0; color:var(--muted); font-size:.95rem; }
  details { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:10px 14px; margin:8px 0; }
  summary { font-weight:700; cursor:pointer; }
"""

FAQ = [
    ('How do I play Stitch Parade?', 'Tap a thread spool and it rides the conveyor belt around the cloth. Whenever it passes a stitch of its own colour that is next in line, it sews one cross. Clear the whole picture to win.'),
    ('What happens when a spool still has thread left after a lap?', 'It parks in the waiting row. If the waiting row is full when another spool finishes a lap, the level is lost, so choose the order of your spools with care. A Magic Needle lets you continue after a fail.'),
    ('Is Stitch Parade free?', 'Yes. Ads show on menus and result screens, or when you choose to watch one. A one-time Remove ads purchase hides all banners and ad offers and makes photo puzzles unlimited.'),
    ('Is my photo uploaded anywhere?', 'No. Photo puzzles are made on your device. The picture is shrunk to a small stitch grid and never sent to us or to any service.'),
    ('Does it need an internet connection?', 'The game itself plays offline. Ads and purchases need a connection.'),
    ('Are the pictures made by AI?', 'The stitch pictures, icon and store graphics were created with AI image tools and turned into cross-stitch patterns by us. The game does not run any AI.'),
]


def faq_html():
    return '\n'.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)


def faq_json():
    import json
    return json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]})


def badge():
    link = PLAY + '&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dhero'
    if LIVE:
        return f'<a class="badge" href="{link}" aria-label="Get it on Google Play">Get it on Google Play</a>'
    return f'<a class="badge soon" href="{link}" aria-label="Coming soon to Google Play">Coming soon to Google Play</a>'


INDEX = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Stitch Parade - cozy cross-stitch puzzle game for Android</title>
<meta name="description" content="Stitch Parade is a cozy Android puzzle game: tap thread spools onto a belt and stitch cross-stitch pictures. Daily puzzles, a gallery and photo puzzles.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}/">
<meta property="og:title" content="Stitch Parade - cozy cross-stitch puzzle game">
<meta property="og:description" content="Tap thread spools onto a belt and stitch cozy cross-stitch pictures. Daily puzzle, gallery, photo puzzles.">
<meta property="og:image" content="{BASE}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<style>{CSS}{EXTRA_CSS}</style>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"VideoGame","@id":"{BASE}/#app","name":"Stitch Parade","operatingSystem":"Android","applicationCategory":"GameApplication","genre":"Puzzle","description":"A cozy cross-stitch puzzle game: tap thread spools onto a conveyor belt and stitch pictures.","url":"{BASE}/","installUrl":"{PLAY}","offers":{{"@type":"Offer","price":"0","priceCurrency":"EUR"}},"publisher":{{"@type":"Organization","@id":"https://apps.kalmarium.com/#org","name":"Kalmarium Services","url":"https://apps.kalmarium.com/"}}}}
</script>
<script type="application/ld+json">{faq_json()}</script>
<script defer src="https://overwatch.kalmarium.com/h.js" data-app="stitch-parade"></script>
</head>
<body>
<main>
<header class="hero">
<h1>Stitch <span>Parade</span></h1>
<p class="byline"><a href="https://apps.kalmarium.com/?utm_source=stitch-parade&amp;utm_medium=byline">By Kalmarium Services</a></p>
<p>A cozy cross-stitch puzzle game for Android. Tap thread spools onto a conveyor belt and watch a picture appear, one stitch at a time.</p>
{badge()}
</header>

<section aria-label="Screenshots" class="shots">
<img src="img/shot-1.jpg" alt="Stitch Parade level with spools riding the belt around a half-stitched picture" width="210" height="420">
<img src="img/shot-2.jpg" alt="Stitch Parade win screen with a finished stitched picture and three stars" width="210" height="420">
<img src="img/shot-3.jpg" alt="Stitch Parade gallery of finished cross-stitch pictures" width="210" height="420">
<img src="img/shot-4.jpg" alt="Stitch Parade daily stitch puzzle with spools on the belt" width="210" height="420">
</section>

<h2>What you get</h2>
<div class="grid">
<div class="card"><h3>Belt puzzle</h3><p>Choose which spool rides next. Spools stitch only their own colour, so order matters.</p></div>
<div class="card"><h3>Hundreds of levels</h3><p>From small 8 by 8 pictures to big 20 by 20 art, each one checked to be solvable.</p></div>
<div class="card"><h3>Daily stitch</h3><p>One puzzle a day, the same for everyone, with a streak that forgives a missed day.</p></div>
<div class="card"><h3>Your gallery</h3><p>Every finished piece is framed and kept. Share a picture of it with friends.</p></div>
<div class="card"><h3>Photo puzzles</h3><p>Turn your own picture into a level. It is processed on your phone and never uploaded.</p></div>
<div class="card"><h3>Calm by design</h3><p>No account, no timers. No ads while you play a level and no surprise full-screen ads.</p></div>
</div>

<h2>Free, with one optional purchase</h2>
<p>Stitch Parade is free to play. Ads appear on menus and result screens, or when you choose to watch one. A one-time Remove ads purchase hides them all and makes photo puzzles unlimited.</p>

<h2>Questions</h2>
{faq_html()}

<footer>
<a href="privacy-policy.html">Privacy policy</a> &middot; <a href="delete-data.html">Delete your data</a> &middot; <a href="mailto:kalmariumservices@gmail.com">kalmariumservices@gmail.com</a><br>
More from Kalmarium: <a href="https://apps.kalmarium.com/?utm_source=stitch-parade&amp;utm_medium=footer">All Kalmarium apps</a><br>
Art in the game and on this page is AI-generated. &copy; 2026 Kalmarium Services B.V.
</footer>
</main>
</body>
</html>
"""

NOT_FOUND = PRIVACY.replace('Privacy Policy - Stitch Parade', 'Page not found - Stitch Parade')


# promo video
PROMO = '<!-- promo-video --><section class="promo-video" itemscope itemtype="https://schema.org/VideoObject" style="max-width:46rem;margin:2rem auto;padding:0 1rem;box-sizing:border-box;min-width:0"><meta itemprop="name" content="Stitch Parade: Cozy cross-stitch puzzles"><meta itemprop="description" content="Stitch Parade is a cozy puzzle about thread and tiny crosses. A conveyor belt runs around a blank piece of cloth. Tap a spool and it rides the belt, sewing one cross every time it passes a stitch of its own colour. Choose which spool goes next and keep the waiting row from overflowing, because a full row loses the level. Pictures grow from small 8 by 8 designs to big 20 by 20 art, and every finished piece is kept in your gallery. A daily stitch gives everyone the same puzzle, and photo puzzles turn one of your own pictures into a level on your device. The pictures are AI-made and turned into patterns by us."><meta itemprop="thumbnailUrl" content="https://stitchparade.kalmarium.com/promo.webp"><meta itemprop="contentUrl" content="https://stitchparade.kalmarium.com/promo.mp4"><meta itemprop="uploadDate" content="2027-01-01T12:00:00+01:00"><meta itemprop="duration" content="PT26S"><h2>Watch the video</h2><video controls playsinline preload="none" poster="promo.webp" width="1280" height="720" aria-label="Stitch Parade: Cozy cross-stitch puzzles" style="display:block;width:100%;max-width:100%;height:auto;aspect-ratio:16/9;border-radius:14px;background:#000"><source src="promo.mp4" type="video/mp4"></video></section><!-- /promo-video -->\n'
PROMO_BEFORE = '<section aria-label="Screenshots"'


def write(name, text):
    if name == "index.html" and PROMO not in text:
        text = text.replace(PROMO_BEFORE, PROMO + PROMO_BEFORE, 1)
    with open(os.path.join(HERE, name), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    write('index.html', INDEX)
    write('privacy-policy.html', PRIVACY)
    write('delete-data.html', DELETE)
    write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
    urls = ['', 'privacy-policy.html', 'delete-data.html']
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          ''.join(f'  <url>\n    <loc>{BASE}/{u}</loc>\n    <lastmod>2026-12-05</lastmod>\n  </url>\n' for u in urls) + '</urlset>\n')
    write('CNAME', 'stitchparade.kalmarium.com')
    write('app-ads.txt', 'google.com, pub-6479185943494314, DIRECT, f08c47fec0942fa0\n')
    write('.nojekyll', '')
    write('README.md', '# Stitch Parade info site\n\nRebuild: `python -I build.py` (set SP_LIVE=1 once the app is published). Images: `python -I make_images.py`.\nPublic repo `gaborkalmar83/stitch-parade-info`, domain stitchparade.kalmarium.com (GitHub Pages).\n')
    print('site written')


if __name__ == '__main__':
    main()
