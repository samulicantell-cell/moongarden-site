"""Build the Moongarden production page from the Design canvas board (LandingV14).

Usage: python3 tools/build.py src.html site/index.html
Edit SITE and WAITLIST_URL below before launch.
"""
import re, sys

SITE = "https://moongarden.studio"  # TODO: final domain (not bought yet)
HIDE_PRICES = False  # True until DEC-41 prices are approved by both founders
WAITLIST_URL = ""  # Google Apps Script web app URL; empty = mailto fallback
WAITLIST_FALLBACK = "mailto:hello@moongarden.studio?subject=Moongarden%20waitlist"

src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f"expected {count} x {old[:80]!r}, found {n}")
    s = s.replace(old, new)


def add_class(style_sub, cls, count=1):
    """Add a class to every element whose style attribute contains style_sub."""
    global s
    pat = re.compile(r'<([a-z0-9-]+)([^<>]*?)\sstyle="([^"]*' + re.escape(style_sub) + r'[^"]*)"')
    ms = list(pat.finditer(s))
    if len(ms) != count:
        raise SystemExit(f"add_class {cls}: expected {count}, found {len(ms)} for {style_sub[:60]!r}")
    for m in reversed(ms):
        tag, attrs, style = m.groups()
        if re.search(r'\sclass="', attrs):
            attrs = re.sub(r'\sclass="([^"]*)"', lambda k: f' class="{k.group(1)} {cls}"', attrs, count=1)
        else:
            attrs += f' class="{cls}"'
        s = s[:m.start()] + f'<{tag}{attrs} style="{style}"' + s[m.end():]


# ---------- assets ----------
for blob, name in {
    "8c7525d4ec418fccb613f35d399077f9": "moon-rocket",
    "2101046513cb0620cc5e9c97e977758d": "watering-can",
    "b935dee081576a267ffb7460d0b76fdd": "scout",
    "e00df0918e3de886a0e2fb05ac4d865a": "star-map",
}.items():
    rep(f'src="/_blob/{blob}"', f'src="/assets/{name}.webp"')
# lazy-load everything below the hero
s = re.sub(r'<img src="/assets/(watering-can|scout|star-map)\.webp"', r'<img loading="lazy" decoding="async" src="/assets/\1.webp"', s)
rep('<script src="./support.js"></script>', '<script src="/support.js"></script>')

# launch lead: portrait instead of the placeholder figure
rep('<svg aria-hidden="true" width="112" height="112" viewBox="0 0 112 112"><circle cx="56" cy="56" r="56" fill="#17143A" opacity=".1"/><circle cx="56" cy="44" r="19" fill="#17143A"/><path d="M20 100c4-22 18-32 36-32s32 10 36 32a56 56 0 0 1-72 0Z" fill="#17143A"/></svg>',
    '<img loading="lazy" decoding="async" src="/assets/launch-lead.webp" alt="Portrait of your launch lead" width="136" height="136" style="display:block;width:136px;height:136px;border-radius:50%;object-fit:cover;position:relative">')

# ---------- head ----------
TITLE = "Moongarden: launch service for family apps and games"
DESC = "We plan, make, test and measure the launch of your family app or game. One team, a fixed price per step, and you make the calls."
rep('<title>Moongarden landing v14, elävät hahmot</title>', f'''<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{SITE}">
<meta name="theme-color" content="#0D0B26">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Moongarden">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/moon-rocket.webp" as="image">''')

FONTS = '''<style>
@font-face{font-family:Inter;font-style:normal;font-weight:400 700;font-display:swap;src:url(/fonts/inter-latin.woff2) format("woff2")}
@font-face{font-family:"JetBrains Mono";font-style:normal;font-weight:400 600;font-display:swap;src:url(/fonts/jetbrains-mono-latin.woff2) format("woff2")}
</style>'''
s = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>', FONTS, s, count=1)
assert "fonts.googleapis" not in s

# ---------- root width ----------
rep("color:#F3F0FF;width:1440px;overflow:hidden", "color:#F3F0FF;width:100%;overflow:hidden")

# ---------- CTA: waitlist ----------
rep('<span class="mg-dl">Get a free Launch Map</span>', '<span class="mg-dl">Join the waitlist</span>', 3)
rep('padding:12px 22px">Get a free Launch Map</a>', 'padding:12px 22px">Join the waitlist</a>')
rep('href="#map" class="btn', 'href="#waitlist" class="btn', 4)

rep('<h2 style="font-size:56px;line-height:1.04">Start with the map.</h2><p style="font-size:20px;line-height:1.45;color:#D9D5F5">Send a link. Get your map in 48 hours. It’s free.</p><div><a href="#waitlist" class="btn mg-beam mg-wave" style="font-size:16px;background:#FFD45E;color:#17143A;padding:15px 26px;flex:none"><span class="mg-wv" aria-hidden="true"></span><span class="mg-dl">Join the waitlist</span></a></div>',
    f'''<h2 id="waitlist" style="font-size:56px;line-height:1.04;scroll-margin-top:120px">Start with the map.</h2><p style="font-size:20px;line-height:1.45;color:#D9D5F5">We’re taking on our first studios soon. Join the waitlist and get your free Launch Map before anyone else.</p>
<form class="mg-wl" data-endpoint="{WAITLIST_URL}" data-fallback="{WAITLIST_FALLBACK}" novalidate>
<label class="mg-sr" for="wl-email">Work email</label>
<input id="wl-email" name="email" type="email" autocomplete="email" required placeholder="you@studio.com">
<input class="mg-hp" name="company_site" tabindex="-1" autocomplete="off" aria-hidden="true">
<button type="submit" class="btn mg-beam mg-wave"><span class="mg-wv" aria-hidden="true"></span><span class="mg-dl">Join the waitlist</span></button>
</form>
<p class="mg-wl-note" role="status" aria-live="polite">We only email you about Moongarden. <a href="/privacy">Privacy</a></p>''')

# nav logo: live logo component from the logo thread
s = re.sub(r'<a href="#top" style="display:flex;align-items:center;gap:10px;font-size:24px[^"]*"><div style="width:34px;height:34px;flex:none;"><svg.*?</svg></div><span>Moongarden</span></a>',
           '<a href="#top" class="mg-logo" aria-label="Moongarden, back to top"><span class="mg-logo-slot"></span></a>', s, count=1, flags=re.S)
assert 'class="mg-logo"' in s
rep('<script src="/support.js"></script>', '<script src="/support.js"></script>\n<script src="/moongarden-logo.js" defer></script>')

# footer: privacy link
rep('<span>Moongarden is a service by CREAM Works, Helsinki.</span><span>Made in Finland</span>',
    '<span>Moongarden is a service by CREAM Works, Helsinki.</span><span class="mg-foot"><a href="/privacy">Privacy</a><span>Made in Finland</span></span>')

# ---------- prices (DEC-41 gate) ----------
if HIDE_PRICES:
    for p in ["€ 5,500", "€ 15,000"]:
        rep(f'margin-bottom:10px">from</span>{p}', 'margin-bottom:10px">&nbsp;</span><span class="mg-tbc">Priced at launch</span>')
    rep('margin-bottom:10px">from</span>€ 2,950<span style="font-size:17px;letter-spacing:0;font-weight:400;color:#CFC8FF"> / month</span>',
        'margin-bottom:10px">&nbsp;</span><span class="mg-tbc">Priced at launch</span>')
    rep("Fixed price per step. You decide after each one.", "A fixed price for each step. You decide after each one.")

# ---------- classes for responsive rules ----------
add_class("justify-content:space-between;padding-top:22px;padding-bottom:22px", "mg-nav")
add_class("display:flex;gap:30px;font-size:16px", "mg-navlinks")
add_class("grid-template-columns:1fr 470px", "mg-hero")
add_class("position:relative;width:470px;height:470px", "mg-heroart")
add_class("border-radius:28px;padding:40px;background:#17123F", "mg-teampanel")
add_class("display:flex;justify-content:space-between;align-items:baseline;margin-bottom:24px", "mg-teamhead")
add_class("grid-template-columns:290px 1fr", "mg-teamgrid")
add_class("display:grid;grid-template-columns:repeat(3,1fr);gap:10px", "mg-agents")
add_class("justify-content:center;gap:18px;margin-top:28px", "mg-steps")
add_class("flex:1;max-width:90px;border-top:1px dashed", "mg-dash", 2)
add_class("position:relative;height:680px", "mg-stage")
add_class("position:absolute;left:418px;top:200px", "mg-can")
for st in ["left:-32px;top:223px", "left:417px;top:30px", "left:978px;top:223px", "left:831px;top:504px", "left:84px;top:504px"]:
    add_class("position:absolute;" + st, "mg-node")
add_class("grid-template-columns:360px 1fr", "mg-diff")
add_class("right:150px;top:-159px;width:230px;height:230px", "mg-scout")
add_class("grid-template-columns:1.25fr 1fr 1fr 40px", "mg-row", 4)
add_class("border-radius:32px;background:#33298A;padding:64px 64px 68px", "mg-price")
add_class("left:64px;right:64px;top:88px", "mg-pline")
add_class("display:grid;grid-template-columns:repeat(4,1fr);gap:44px", "mg-tiers")
add_class("border-radius:28px;padding:64px 56px;display:flex", "mg-cta")
add_class("width:340px;height:340px;flex:none", "mg-ctaart")
add_class("padding-top:40px;padding-bottom:48px;display:flex", "mg-footer")

CSS = '''<style>
html{scroll-behavior:smooth}
.mg-logo-slot{display:block;height:28px;aspect-ratio:879.15/131.25}
.mg-logo{display:flex;align-items:center}
.mg-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.mg-hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.mg-wl{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}
.mg-wl input[type=email]{flex:1 1 260px;min-width:0;font:inherit;font-size:16px;color:#F3F0FF;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.3);border-radius:999px;padding:14px 22px;outline:none}
.mg-wl input[type=email]::placeholder{color:#8E89B8}
.mg-wl input[type=email]:focus{border-color:#FFD45E;box-shadow:0 0 0 3px rgba(255,212,94,.25)}
.mg-wl button{font:inherit;font-size:16px;background:#FFD45E;color:#17143A;padding:15px 26px;border:0;cursor:pointer;flex:none}
.mg-wl button[disabled]{opacity:.6;cursor:wait}
.mg-wl-note{font-size:14px;color:#A7A2CC}
.mg-wl-note a{color:#D9D5F5;text-decoration:underline}
.mg-wl-note.ok{color:#4ADE9A;font-size:16px}
.mg-wl-note.err{color:#FF8A73}
.mg-tbc{font-size:22px;letter-spacing:-0.01em;color:#CFC8FF}
.mg-foot{display:flex;gap:24px}.mg-foot a{color:#A7A2CC}.mg-foot a:hover{color:#F3F0FF}
a:focus-visible,button:focus-visible{outline:2px solid #FFD45E;outline-offset:3px}
@media (max-width:1180px){
 .mg-stage{height:auto!important;display:grid;grid-template-columns:repeat(5,1fr);gap:22px 18px;padding:24px 24px 32px}
 .mg-stage>svg,.mg-stage .mg-ship{display:none}
 .mg-can{position:relative!important;left:auto!important;top:auto!important;grid-column:1/-1;justify-self:center;zoom:.733}
 .mg-node{position:static!important;width:auto!important;align-items:flex-start!important;text-align:left!important;border-top:1px solid rgba(255,255,255,.14);padding-top:14px}
 .mg-tiers{grid-template-columns:repeat(2,1fr)!important}
 .mg-agents{grid-template-columns:repeat(2,1fr)!important}
 .mg-pline{display:none}
}
@media (max-width:900px){
 .mg-navlinks{display:none!important}
 .mg-hero{grid-template-columns:1fr!important;gap:8px!important;padding-top:24px!important}
 .mg-heroart{order:-1;justify-self:center;zoom:.62}
 .hh{font-size:42px!important}
 h2[style*="font-size:56px"]{font-size:38px!important}
 h2[style*="font-size:40px"]{font-size:30px!important}
 .mg-teampanel{padding:22px!important}
 .mg-teamhead{flex-direction:column;gap:6px}
 .mg-teamgrid{grid-template-columns:1fr!important}
 .mg-agents{grid-template-columns:repeat(2,1fr)!important}
 .mg-steps{flex-direction:column;align-items:flex-start!important;gap:10px!important}
 .mg-dash{display:none}
 .mg-diff{grid-template-columns:1fr!important}
 .mg-stage{grid-template-columns:repeat(2,1fr)}
 .mg-scout{width:150px!important;height:150px!important;right:10px!important;top:-104px!important}
 .mg-scout img{width:150px!important;height:150px!important}
 .mg-row{grid-template-columns:1.1fr 1fr 1fr 30px!important;gap:10px!important;font-size:14.5px!important}
 .mg-price{padding:32px 24px!important}
 .mg-tiers h3{font-size:28px!important}
 .mg-tiers span[style*="font-size:42px"]{font-size:34px!important;margin-top:12px!important;padding-top:16px!important}
 .mg-tiers span[style*="min-height:50px"]{min-height:0!important}
 .mg-q{grid-template-columns:1fr!important;gap:8px!important}
 .mg-cta{flex-direction:column;align-items:flex-start!important;padding:36px 24px!important;gap:8px!important}
 .mg-ctaart{order:-1;align-self:center;margin:0!important;zoom:.65}
 .mg-footer{flex-direction:column;gap:10px}
}
@media (max-width:600px){
 .mg-nav{padding-left:20px!important;padding-right:20px!important}
 .mg-nav>a.btn{padding:10px 16px!important;font-size:14px!important}
 div[style*="max-width:1200px"]{padding-left:20px!important;padding-right:20px!important}
 .hh{font-size:36px!important}
 h2[style*="font-size:56px"]{font-size:32px!important}
 p[style*="font-size:22px"]{font-size:19px!important}
 .mg-agents{grid-template-columns:1fr!important}
 .mg-stage{grid-template-columns:1fr}
 .mg-tiers{grid-template-columns:1fr!important;gap:28px!important}
 .mg-row{grid-template-columns:1fr 1fr!important}
 .mg-row>span:nth-child(1){grid-column:1/-1;font-weight:500}
 .mg-row>span:nth-child(4){display:none}
 .mg-wl button{width:100%;justify-content:center}
}
</style>
<script>
document.addEventListener("submit",function(e){
 var f=e.target;if(!f.classList||!f.classList.contains("mg-wl"))return;
 e.preventDefault();
 var note=f.parentNode.querySelector(".mg-wl-note"),inp=f.querySelector("input[type=email]"),btn=f.querySelector("button");
 var email=(inp.value||"").trim();
 if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)){note.className="mg-wl-note err";note.textContent="Please check the email address.";inp.focus();return}
 if(f.querySelector(".mg-hp").value)return;
 var ep=f.getAttribute("data-endpoint");
 if(!ep){location.href=f.getAttribute("data-fallback")+"&body="+encodeURIComponent("Add me to the waitlist: "+email);return}
 btn.disabled=true;
 var body=new URLSearchParams({email:email,lang:document.documentElement.lang||"en",page:location.pathname,ref:document.referrer||""});
 fetch(ep,{method:"POST",mode:"no-cors",body:body}).then(function(){
  f.style.display="none";note.className="mg-wl-note ok";note.textContent="You’re on the list. We’ll email you when we open.";
 }).catch(function(){btn.disabled=false;note.className="mg-wl-note err";note.textContent="Something went wrong. Please try again."});
});
</script>
<script>
/* The canvas runtime owns the page DOM, so the live logo lives in a shadow root it never touches. */
(function mount(){
 var slot=document.querySelector(".mg-logo-slot");
 if(!slot||!customElements.get("moongarden-logo")){return requestAnimationFrame(mount)}
 if(slot.shadowRoot)return;
 slot.attachShadow({mode:"open"}).innerHTML='<moongarden-logo theme="dark" style="height:28px"></moongarden-logo>';
})();
</script>
<script defer src="/_vercel/insights/script.js"></script>'''
rep("</head>", CSS + "\n</head>")

open(out, "w", encoding="utf-8").write(s)
print("ok", out, len(s))
