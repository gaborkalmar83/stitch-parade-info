"""Legal pages for the Stitch Parade info site. Imported by build.py."""

CSS = """
  :root { --bg:#F6EEDC; --text:#3B2A20; --muted:#6B5444; --card:#FBF6E9; --line:#DCCFB4; --accent:#C8432B; --teal:#1F6B68; --link:#1F6B68; }
  @media (prefers-color-scheme: dark) {
    :root { --bg:#1E2628; --text:#F1E9D8; --muted:#C2B59F; --card:#2A3437; --line:#475355; --accent:#F0735A; --teal:#6CC3BE; --link:#7FD0CB; }
  }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--text); font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
  main { max-width:760px; margin:0 auto; padding:32px 20px 64px; }
  h1 { font-size:2.3rem; line-height:1.08; margin:0 0 6px; letter-spacing:-0.02em; font-family:Georgia,"Noto Serif",serif; color:var(--teal); }
  h1 span { color:var(--accent); }
  h2 { font-size:1.2rem; margin:30px 0 6px; }
  p.lead { color:var(--muted); margin:0 0 20px; }
  a { color:var(--link); }
  footer { color:var(--muted); font-size:.9rem; margin-top:40px; }
"""


def shell(title, desc, canon, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<style>{CSS}</style>
<link rel="canonical" href="https://stitchparade.kalmarium.com/{canon}">
<link rel="icon" type="image/png" sizes="48x48" href="favicon.png">
<script defer src="https://overwatch.kalmarium.com/h.js" data-app="stitch-parade"></script>
</head>
<body>
<main>
<h1>Stitch <span>Parade</span></h1>
{body}
<footer><a href="./">Stitch Parade home</a> &middot; &copy; 2026 Kalmarium Services B.V.</footer>
</main>
</body>
</html>
"""


PRIVACY = shell(
    "Privacy Policy - Stitch Parade",
    "Privacy policy for the Stitch Parade app by Kalmarium Services: what the game stores, how ads and your photos are handled, and how to contact us.",
    "privacy-policy.html",
    """<p class="lead">Privacy policy. Last updated: 5 December 2026.</p>

<p>Stitch Parade is an Android puzzle game made by Kalmarium Services B.V., the Netherlands ("we").</p>

<h2>What the app stores</h2>
<p>Your progress, coins, boosters, finished pictures (the gallery), daily streak and settings are stored only on your device. There is no account and no sign-up, and none of this is sent to us. Uninstalling the app removes it.</p>

<h2>Your photos</h2>
<p>The optional photo puzzle lets you choose a picture from your gallery or take one with your camera app. The picture is shrunk and turned into a small grid of coloured stitches on your device. It is never uploaded, never sent to us or to any service, and the original picture is not kept by the app. Only the small stitch pattern you make is saved in your gallery on the device. The app does not request the camera permission itself: taking a photo opens your phone's own camera app, and choosing a photo opens the system photo picker, which gives the app access only to the picture you pick.</p>

<h2>Ads</h2>
<p>The free version shows a banner ad on menu and result screens from Google AdMob, and you can choose to watch a rewarded video ad to continue after a fail, double your coins or earn an extra photo puzzle. There are no ads while you play a level and no full-screen ads you did not ask for. To show and measure ads, Google and its partners may collect and process your advertising ID, IP address (which gives an approximate location), device information and ad interactions. In the European Economic Area, the United Kingdom and Switzerland the app asks for your consent before any ad is requested, and you can change your choice at any time under Settings, Ad privacy options. More about how Google uses data: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a>.</p>
<p>The one-time Remove ads purchase removes all ads, and with them all ad-related data collection in the app.</p>

<h2>Purchases</h2>
<p>Purchases (Remove ads, the starter pack and coin packs) are handled by Google Play Billing. We receive no payment details. The store tells the app only whether your Google account owns a purchase, so it can be restored on any device.</p>

<h2>Ratings</h2>
<p>The app may occasionally ask you to rate it using the in-app review prompt of Google Play. Google handles the review; we do not receive any personal data from it.</p>

<h2>Problem log</h2>
<p>The app keeps a short problem log on your device: error messages, slow frames and moments when the screen froze, each with a time stamp, up to the last 60 lines. It stays on your device and is never uploaded. Under Settings, Diagnostics you can read it, copy it or clear it. We see a log only if you choose to send it to us yourself. There is no crash-reporting service or analytics SDK in the app.</p>

<h2>Notifications</h2>
<p>The app does not send push notifications and has no server.</p>

<h2>Artwork and AI</h2>
<p>The stitch pictures, icon and store graphics were created with the help of an AI image generator, then turned into cross-stitch patterns and edited by us. The app itself does not run any AI service and sends no data to any AI service.</p>

<h2>Website visits</h2>
<p>This website counts page views with a cookie-free script that stores nothing on your device and sends only the page address, the referring website and the country (derived from your network address, which is not kept). It is switched off if your browser sends Do Not Track.</p>

<h2>Children</h2>
<p>The app is not directed at children under 13.</p>

<h2>Your rights</h2>
<p>Under the GDPR you have the right to access, correct or delete personal data and to object to processing. Because we hold no personal data about you ourselves, requests about advertising data are handled by Google; you can also reset or delete your advertising ID in your Android settings. For step-by-step deletion instructions see <a href="delete-data.html">delete-data.html</a>.</p>

<h2>Contact</h2>
<p>Kalmarium Services B.V. - <a href="mailto:kalmariumservices@gmail.com">kalmariumservices@gmail.com</a></p>
""",
)

DELETE = shell(
    "Delete your data - Stitch Parade",
    "How to delete your Stitch Parade data: what is stored on your device, how ad data works and how to ask us for help.",
    "delete-data.html",
    """<p class="lead">Delete your data. Last updated: 5 December 2026.</p>

<p>Stitch Parade has no account and no server of ours, so everything it stores is on your own device. This page explains how to delete it, and how to ask us to delete anything we might hold.</p>

<h2>1. Data on your device</h2>
<p>Your progress, coins, boosters, gallery pieces (including stitch patterns made from your photos), streak and settings are stored only on your phone or tablet. To delete them: open Android Settings, Apps, Stitch Parade, Storage, Clear storage. Uninstalling the app also removes them. The original photos you picked stay in your own photo library and are never copied by the app.</p>

<h2>2. Advertising data (Google AdMob)</h2>
<p>The free version shows ads from Google AdMob, which may use your advertising ID. You can reset or delete your advertising ID in Android Settings, Privacy, Ads, and you can change your consent in the app under Settings, Ad privacy options. The one-time Remove ads purchase removes all ads.</p>

<h2>3. Purchases</h2>
<p>Purchase records are held by Google Play under your Google account, not by us. See your Google Play order history for details.</p>

<h2>4. Ask us to delete data</h2>
<p>If you believe we hold any personal data about you, email <a href="mailto:kalmariumservices@gmail.com?subject=Stitch%20Parade%20data%20deletion%20request">kalmariumservices@gmail.com</a> with the subject "Stitch Parade data deletion request". We will confirm within 30 days. In practice we hold no personal data ourselves, so we will tell you which of the steps above applies to you.</p>

<p><a href="privacy-policy.html">Read the full privacy policy</a></p>
""",
)
