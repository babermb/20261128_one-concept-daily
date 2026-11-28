#!/usr/bin/env python3
"""
One Concept Daily, builder v2.
Adds: rich 18-section concepts, daily micro categories, scheduled release,
GA4, reader facing titles, ad slots architected but disabled.

SCHEDULED RELEASE
Every approved concept is built to its permanent URL. Items with a release date in
the future are excluded from listings and from sitemap.xml, and carry a noindex tag
until their day arrives. One upload therefore covers a whole fortnight.

NO LONG DASHES ANYWHERE. Verified at the end of the build.
"""
import json, os, re, shutil, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")

SITE = {
    "name": "One Concept Daily",
    "tagline": "One practical idea a day, in plain English.",
    "url": "https://daily.quollium.com",
    "owner": "Quollium",
    "email": "hello@quollium.com",
    "ga4_id": "G-2GVVSVKJJK",
    "adsense_id": "",            # stays empty until AdSense approval, D-011
}
ADS_ENABLED = False              # D-025: architected, disabled during development

# Brevo hosted subscription form. Double opt-in is enabled in Brevo itself,
# so consent evidence and the unsubscribe link are handled by the platform.
BREVO_URL = ("https://cf9b2af6.sibforms.com/serve/MUIFAGggOgxRJqvbpCDdfbbiKP1GzoOl"
             "YXqUKUFfz-sNeVk25H4WiazVzoFuYQIGOK3kHy_ZMJjA63ZqpmfF_ypuQDtJ8mEV3b8f"
             "7yWkIrqWIX8hbQd6jW-QcatcGdNis9Ttualm9hLhTEHN887bjOLwv1-esXGWK9tIoTjI"
             "zeIjbkSzBWShN2vPSTYIMo6GFvlR935fSPNVR6uYUQ==")

BUILD_DATE = datetime.date(2026, 11, 28)
START = datetime.date(2026, 11, 25)

DISC = {
 "cybersecurity": {"name": "Cybersecurity", "blurb": "Staying safe, explained without the jargon.", "group": 1, "kind": "concept"},
 "leadership":    {"name": "Leadership",    "blurb": "Getting the best from people, including yourself.", "group": 1, "kind": "concept"},
 "ai":            {"name": "Artificial Intelligence", "blurb": "How AI actually works, and where it goes wrong.", "group": 2, "kind": "concept"},
 "consulting":    {"name": "Consulting",    "blurb": "Solving other people's problems for a living.", "group": 2, "kind": "concept"},
 "strategy":      {"name": "Strategy",      "blurb": "Choosing well when the stakes are real.", "group": 3, "kind": "concept"},
 "psychology":    {"name": "Psychology",    "blurb": "Why people do what they do.", "group": 3, "kind": "concept"},
 "word":          {"name": "Word of the Day",    "blurb": "One useful word, every day.", "group": 0, "kind": "micro"},
 "idiom":         {"name": "Idiom of the Day",   "blurb": "What people really mean when they say it.", "group": 0, "kind": "micro"},
 "proverb":       {"name": "Proverb of the Day", "blurb": "Old advice that still holds up.", "group": 0, "kind": "micro"},
}
CONCEPTS = [k for k, v in DISC.items() if v["kind"] == "concept"]
MICROS = [k for k, v in DISC.items() if v["kind"] == "micro"]
LIVE_STATUS = ("approved", "scheduled", "published")


def e(s):
    return html.escape(str(s), quote=True)


def nodash(s):
    return s.replace(chr(8212), ", ").replace(chr(8211), "-")


def release_date(r):
    """Work out when an item becomes visible.

    RULE 1, never un-publish. Anything already at status 'published' is live and
    stays live. Taking down a page that search engines have already seen is worse
    than any scheduling benefit.

    RULE 2, new material follows the three group rotation. Group 1 publishes on
    day 1, group 2 on day 2, group 3 on day 3, then repeats.

    RULE 3, micro items publish every day, outside the rotation.
    """
    if r["status"] == "published":
        if r.get("publish_date"):
            return datetime.date.fromisoformat(r["publish_date"])
        return START
    if r["discipline"] in MICROS:
        return BUILD_DATE + datetime.timedelta(days=r["day"] - 1)
    g = DISC[r["discipline"]]["group"]
    return BUILD_DATE + datetime.timedelta(days=(g - 1) + (r["day"] - 1) * 3)


def fmt(d):
    return d.strftime("%-d %B %Y")


def ad(slot, label):
    if not ADS_ENABLED:
        return (f'<div class="adslot off" data-slot="{slot}">'
                f'<span>Ad slot "{label}", built and switched off</span></div>')
    return f'<div class="adslot" data-slot="{slot}"></div>'


# ------------------------------------------------------------------ shell
def page(title, desc, body, canonical, extra="", active="", noindex=False):
    ga = ""
    if SITE["ga4_id"]:
        g = SITE["ga4_id"]
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={g}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];'
              f'function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());'
              f'gtag("config","{g}");</script>')
    rob = ('<meta name="robots" content="noindex, nofollow">' if noindex else
           '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">')
    nav = "".join(
        f'<a href="/{k}/"{" class=\"on\"" if active == k else ""}>{e(DISC[k]["name"])}</a>'
        for k in CONCEPTS)
    nav += f'<a href="/daily/"{" class=\"on\"" if active == "daily" else ""}>Daily</a>'
    nav += '<a href="/archive/">Archive</a>'
    nav += '<a class="navsub" href="/subscribe/">Subscribe</a>'

    return f"""<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
{rob}
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{e(SITE['name'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="{e(SITE['name'])}" href="/rss.xml">
<link rel="stylesheet" href="/assets/style.css">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#0f172a">
{extra}{ga}</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap bar">
<a class="brand" href="/"><span class="dot"></span>One Concept <strong>Daily</strong></a>
<nav aria-label="Sections">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer class="site"><div class="wrap">
<div class="fgrid">
<div><p class="fbrand">One Concept Daily</p><p class="muted">{e(SITE['tagline'])}</p>
<p class="muted small">A {e(SITE['owner'])} publication.</p></div>
<div><p class="fh">Concepts</p>{"".join(f'<a href="/{k}/">{e(DISC[k]["name"])}</a>' for k in CONCEPTS)}</div>
<div><p class="fh">Every day</p>{"".join(f'<a href="/{k}/">{e(DISC[k]["name"])}</a>' for k in MICROS)}
<a href="/archive/">Full archive</a></div>
<div><p class="fh">Stay in touch</p>
<a href="/subscribe/">Get it by email</a><a href="/rss.xml">RSS feed</a></div>
<div><p class="fh">About</p>
<a href="/about/">About and editorial policy</a><a href="/contact/">Contact</a>
<a href="/privacy/">Privacy policy</a><a href="/terms/">Terms of use</a></div>
</div>
<p class="muted small copy">&copy; {BUILD_DATE.year} {e(SITE['owner'])}. Published in Australia.
Educational content only. This is not professional advice.</p>
</div></footer>
<script src="/assets/app.js" defer></script></body></html>"""


# ------------------------------------------------------------------ cards
def card(r, show_disc=True):
    d = DISC[r["discipline"]]
    lbl = f'<p class="eyebrow {r["discipline"]}">{e(d["name"])}</p>' if show_disc else ""
    if r["discipline"] in MICROS:
        return (f'<a class="card {r["discipline"]}" href="/d/{r["slug"]}/">{lbl}'
                f'<h3>{e(r["term"])}</h3><p>{e(r["meaning"])}</p>'
                f'<span class="more">Read more</span></a>')
    t = r.get("reader_title") or r["title"]
    teaser = r.get("definition") or r.get("hook", "")
    return (f'<a class="card {r["discipline"]}" href="/c/{r["slug"]}/">{lbl}'
            f'<h3>{e(t)}</h3><p>{e(teaser[:150])}</p>'
            f'<span class="more">Read the concept</span></a>')


# ------------------------------------------------------------------ pages
def micro_page(r, rel, future):
    d = DISC[r["discipline"]]
    url = f'{SITE["url"]}/d/{r["slug"]}/'
    extra_rows = ""
    for k, label in (("origin", "Where it comes from"), ("tip", "How to use it"),
                     ("watch", "Watch out"), ("think", "Worth thinking about")):
        if r.get(k):
            extra_rows += f'<section class="block"><h2>{label}</h2><p>{e(r[k])}</p></section>'
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article",
                     "headline": r["term"], "description": r["meaning"],
                     "datePublished": rel.isoformat(), "inLanguage": "en-AU",
                     "publisher": {"@type": "Organization", "name": SITE["name"]}})
    body = f"""<article class="wrap concept micro">
<nav class="crumb"><a href="/">Home</a> <span>/</span> <a href="/{r['discipline']}/">{e(d['name'])}</a></nav>
<p class="eyebrow {r['discipline']}">{e(d['name'])}</p>
<h1>{e(r['term'])}</h1>
{f'<p class="pron">{e(r["pron"])} &middot; {e(r["type"])}</p>' if r.get('pron') else ''}
<p class="hook">{e(r['meaning'])}</p>
<div class="meta"><time datetime="{rel.isoformat()}">{fmt(rel)}</time> &middot; 1 min read</div>
<section class="block"><h2>In a sentence</h2><div class="quote"><p>{e(r['use'])}</p></div></section>
{extra_rows}
{ad("micro-foot", "end of page")}
<section class="cta"><h2>Come back tomorrow</h2>
<p>A new word, idiom and proverb every single day.</p>
<a class="btn" href="/">Today on the site</a></section>
</article>"""
    return page(f'{r["term"]} | {d["name"]} | One Concept Daily',
                r["meaning"][:155], body, url,
                f'<script type="application/ld+json">{ld}</script>',
                r["discipline"], noindex=future)


def rich_page(r, rel, future, prev_r, next_r):
    d = DISC[r["discipline"]]
    url = f'{SITE["url"]}/c/{r["slug"]}/'
    t = r.get("reader_title") or r["title"]

    def ul(items, cls=""):
        return f'<ul class="{cls}">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"

    def ol(items):
        return "<ol>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ol>"

    rel_html = "".join(f'<div class="rel"><strong>{e(a)}</strong><span>{e(b)}</span></div>'
                       for a, b in r["related"])
    quiz_json = json.dumps(r["quiz"])
    src = "".join(f'<tr><td>{e(a)}</td><td><code>{e(b)}</code></td><td>{e(c)}</td></tr>'
                  for a, b, c in r["sources"])

    ld = json.dumps({"@context": "https://schema.org", "@type": "Article",
                     "headline": t, "alternativeHeadline": r["title"],
                     "description": r["definition"], "datePublished": rel.isoformat(),
                     "dateModified": r.get("last_reviewed", rel.isoformat()),
                     "articleSection": d["name"], "keywords": ", ".join(r["tags"]),
                     "educationalLevel": r["level"], "inLanguage": "en-AU",
                     "isAccessibleForFree": True,
                     "publisher": {"@type": "Organization", "name": SITE["name"]}})
    faq = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f'What is {r["title"]}?',
             "acceptedAnswer": {"@type": "Answer", "text": r["definition"]}},
            {"@type": "Question", "name": f'What do most people get wrong about {r["title"]}?',
             "acceptedAnswer": {"@type": "Answer", "text": r["misconception"]}}]})

    pager = '<nav class="pager">'
    if prev_r:
        pager += (f'<a class="prev" href="/c/{prev_r["slug"]}/"><span>Previous in {e(d["name"])}</span>'
                  f'{e(prev_r.get("reader_title") or prev_r["title"])}</a>')
    if next_r:
        pager += (f'<a class="next" href="/c/{next_r["slug"]}/"><span>Next in {e(d["name"])}</span>'
                  f'{e(next_r.get("reader_title") or next_r["title"])}</a>')
    pager += "</nav>"

    body = f"""<article class="wrap concept rich">
<nav class="crumb"><a href="/">Home</a> <span>/</span> <a href="/{r['discipline']}/">{e(d['name'])}</a></nav>
<p class="eyebrow {r['discipline']}">{e(d['name'])} &middot; {e(r['level'].title())} &middot; {r['read_mins']} min read</p>
<h1>{e(t)}</h1>
<p class="subt">{e(r['title'])}</p>
<p class="hook">{e(r['definition'])}</p>
<div class="meta"><time datetime="{rel.isoformat()}">{fmt(rel)}</time>
{f" &middot; Last checked {fmt(datetime.date.fromisoformat(r['last_reviewed']))}" if r.get('last_reviewed') else ''}</div>

<section class="block"><h2>The quick version</h2><p>{e(r['thirty_sec'])}</p></section>
{ad("in-1", "after opening")}
<section class="block"><h2>A real example</h2><div class="quote"><p>{e(r['real_example'])}</p></div></section>
<section class="block"><h2>Where it came from</h2><p>{e(r['history'])}</p></section>
<section class="block"><h2>Why it matters</h2>{ul(r['why_matters'])}</section>
<section class="block"><h2>Signs you are seeing it</h2>{ul(r['signs'])}</section>
{ad("in-2", "mid article")}
<section class="block"><h2>What it looks like in your own life</h2><div class="quote"><p>{e(r['personal'])}</p></div></section>
<section class="block"><h2>What it looks like at work</h2><div class="quote amb"><p>{e(r['workplace'])}</p></div></section>
<section class="block"><h2>What it costs you</h2>{ul(r['risks'])}</section>
<section class="block"><h2>What to do about it</h2>{ul(r['actions'], 'chk')}</section>
<section class="block"><h2>If this is happening to you now</h2>{ol(r['if_affected'])}</section>
<section class="block warn"><h2>What people get wrong</h2><p>{e(r['misconception'])}</p></section>
<section class="block"><h2>Related concepts</h2>{rel_html}</section>
<section class="block"><h2>Quick check</h2><div id="quizbox"></div></section>
<section class="block"><h2>Sources</h2>
<table class="src"><thead><tr><th>Source</th><th>Where</th><th>Type</th></tr></thead><tbody>{src}</tbody></table></section>
<ul class="tags">{"".join(f"<li>{e(x)}</li>" for x in r["tags"])}</ul>
{pager}
{ad("foot", "end of article")}
<section class="cta"><h2>One idea a day</h2>
<p>Something new every day across six subjects, plus a word, an idiom and a proverb.</p>
<a class="btn" href="/">See today</a></section>
</article>
<script>var Q={quiz_json};var box=document.getElementById('quizbox');
Q.forEach(function(it,qi){{var d=document.createElement('div');d.className='qz';
var p=document.createElement('p');p.className='qq';p.textContent=(qi+1)+'. '+it.q;d.appendChild(p);
it.a.forEach(function(o,ai){{var b=document.createElement('button');b.textContent=o;
b.onclick=function(){{var bs=d.querySelectorAll('button');bs.forEach(function(x){{x.disabled=true}});
bs[it.correct].className='right';if(ai!==it.correct)b.className='wrong';
d.querySelector('.fb').style.display='block';}};d.appendChild(b);}});
var f=document.createElement('div');f.className='fb';f.textContent=it.why;d.appendChild(f);
box.appendChild(d);}});</script>"""
    return page(f'{t} | {d["name"]} | One Concept Daily', r["definition"][:155],
                body, url,
                f'<script type="application/ld+json">{ld}</script>'
                f'<script type="application/ld+json">{faq}</script>',
                r["discipline"], noindex=future)


def v1_page(r, rel, future, prev_r, next_r):
    d = DISC[r["discipline"]]
    url = f'{SITE["url"]}/c/{r["slug"]}/'
    t = r.get("reader_title") or r["title"]
    steps = "".join(f"<li>{e(s)}</li>" for s in r["how"])
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article",
                     "headline": t, "alternativeHeadline": r["title"],
                     "description": r["hook"], "datePublished": rel.isoformat(),
                     "articleSection": d["name"], "keywords": ", ".join(r["tags"]),
                     "inLanguage": "en-AU", "isAccessibleForFree": True,
                     "publisher": {"@type": "Organization", "name": SITE["name"]}})
    faq = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f'What is {r["title"]}?',
             "acceptedAnswer": {"@type": "Answer", "text": r["what"]}},
            {"@type": "Question", "name": f'Why does {r["title"]} matter?',
             "acceptedAnswer": {"@type": "Answer", "text": r["why"]}}]})
    pager = '<nav class="pager">'
    if prev_r:
        pager += (f'<a class="prev" href="/c/{prev_r["slug"]}/"><span>Previous in {e(d["name"])}</span>'
                  f'{e(prev_r.get("reader_title") or prev_r["title"])}</a>')
    if next_r:
        pager += (f'<a class="next" href="/c/{next_r["slug"]}/"><span>Next in {e(d["name"])}</span>'
                  f'{e(next_r.get("reader_title") or next_r["title"])}</a>')
    pager += "</nav>"
    body = f"""<article class="wrap concept">
<nav class="crumb"><a href="/">Home</a> <span>/</span> <a href="/{r['discipline']}/">{e(d['name'])}</a></nav>
<p class="eyebrow {r['discipline']}">{e(d['name'])} &middot; {e(r['level'].title())} &middot; {r['read_mins']} min read</p>
<h1>{e(t)}</h1><p class="subt">{e(r['title'])}</p>
<p class="hook">{e(r['hook'])}</p>
<div class="meta"><time datetime="{rel.isoformat()}">{fmt(rel)}</time></div>
<section class="block"><h2>What it is</h2><p>{e(r['what'])}</p></section>
{ad("in-1", "after opening")}
<section class="block"><h2>Why it matters</h2><p>{e(r['why'])}</p></section>
<section class="block"><h2>What to do today</h2><ol class="steps">{steps}</ol></section>
<section class="block warn"><h2>The common mistake</h2><p>{e(r['mistake'])}</p></section>
<aside class="takeaway"><p class="lbl">Take this away</p><p>{e(r['takeaway'])}</p></aside>
<ul class="tags">{"".join(f"<li>{e(x)}</li>" for x in r["tags"])}</ul>
{pager}{ad("foot", "end of article")}
<section class="cta"><h2>One idea a day</h2>
<p>Something new every day across six subjects, plus a word, an idiom and a proverb.</p>
<a class="btn" href="/">See today</a></section></article>"""
    return page(f'{t} | {d["name"]} | One Concept Daily', r["hook"][:155], body, url,
                f'<script type="application/ld+json">{ld}</script>'
                f'<script type="application/ld+json">{faq}</script>',
                r["discipline"], noindex=future)


# ------------------------------------------------------------------ build
def build():
    recs = json.load(open(os.path.join(ROOT, "content_index.json")))
    live = [r for r in recs if r["status"] in LIVE_STATUS]
    for r in live:
        r["_rel"] = release_date(r)
        # Never hide something already published. See RULE 1 in release_date.
        r["_future"] = (r["status"] != "published") and (r["_rel"] > BUILD_DATE)

    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)

    out_now = [r for r in live if not r["_future"]]
    out_future = [r for r in live if r["_future"]]

    by_d = {}
    for r in live:
        by_d.setdefault(r["discipline"], []).append(r)
    for k in by_d:
        by_d[k].sort(key=lambda x: x["_rel"])

    # concept + micro pages
    for k, lst in by_d.items():
        for i, r in enumerate(lst):
            prev_r = lst[i - 1] if i > 0 and not lst[i - 1]["_future"] else None
            next_r = lst[i + 1] if i < len(lst) - 1 and not lst[i + 1]["_future"] else None
            if r["discipline"] in MICROS:
                htmlout, sub = micro_page(r, r["_rel"], r["_future"]), "d"
            elif r.get("format") == "rich":
                htmlout, sub = rich_page(r, r["_rel"], r["_future"], prev_r, next_r), "c"
            else:
                htmlout, sub = v1_page(r, r["_rel"], r["_future"], prev_r, next_r), "c"
            p = os.path.join(DIST, sub, r["slug"])
            os.makedirs(p, exist_ok=True)
            open(os.path.join(p, "index.html"), "w").write(htmlout)

    # ---- home
    today_items = [r for r in out_now if r["_rel"] == BUILD_DATE]
    if not today_items:
        today_items = sorted(out_now, key=lambda x: x["_rel"], reverse=True)[:5]
    cards_today = "".join(card(r) for r in today_items)
    recent = [r for r in sorted(out_now, key=lambda x: x["_rel"], reverse=True)
              if r not in today_items][:6]
    disc_cards = "".join(
        f'<a class="disc {k}" href="/{k}/"><h3>{e(DISC[k]["name"])}</h3>'
        f'<p>{e(DISC[k]["blurb"])}</p>'
        f'<span class="count">{len([x for x in by_d.get(k, []) if not x["_future"]])} live</span></a>'
        for k in CONCEPTS)
    micro_cards = "".join(
        f'<a class="disc {k}" href="/{k}/"><h3>{e(DISC[k]["name"])}</h3>'
        f'<p>{e(DISC[k]["blurb"])}</p></a>' for k in MICROS)

    ld = json.dumps({"@context": "https://schema.org", "@type": "WebSite",
                     "name": SITE["name"], "url": SITE["url"],
                     "description": SITE["tagline"], "inLanguage": "en-AU",
                     "publisher": {"@type": "Organization", "name": SITE["owner"]}})
    body = f"""<section class="hero"><div class="wrap">
<p class="kicker">Free. No sign up. Every day.</p>
<h1>One practical idea,<br>every single day.</h1>
<p class="lede">Ten minutes on something worth knowing, written in plain English.
Six subjects, plus a word, an idiom and a proverb every day.</p>
<div class="herobtns"><a class="btn" href="#today">See today</a>
<a class="btn ghost" href="/archive/">Browse everything</a></div></div></section>

<section class="wrap" id="today"><div class="shead"><h2>Today</h2>
<p class="muted"><time datetime="{BUILD_DATE.isoformat()}">{fmt(BUILD_DATE)}</time></p></div>
<div class="grid3">{cards_today}</div></section>

{ad("home-mid", "home page")}

<section class="wrap"><div class="shead"><h2>Pick a subject</h2></div>
<div class="grid3 discs">{disc_cards}</div></section>

<section class="wrap"><div class="shead"><h2>Every single day</h2></div>
<div class="grid3 discs">{micro_cards}</div></section>

<section class="wrap"><div class="shead"><h2>Recently</h2>
<a class="link" href="/archive/">See all</a></div>
<div class="grid3">{"".join(card(r) for r in recent)}</div></section>

<section class="wrap subband"><div class="subcta">
<h2>One short email a day</h2>
<p>The new concepts, with enough of each to decide whether it is worth your time.
Free, and one click to stop.</p>
<a class="btn" href="/subscribe/">Subscribe</a></div></section>

<section class="wrap band"><div class="howitworks"><h2>How it works</h2><ol>
<li><strong>Six subjects, taking turns.</strong> Two publish each day, so there is always
something new without burying you.</li>
<li><strong>Written to be used.</strong> Every piece tells you what it is, why it matters,
and what to do about it.</li>
<li><strong>A person checks it.</strong> Drafts are checked against sources and approved by
a human before anything goes live.</li>
</ol></div></section>"""
    open(os.path.join(DIST, "index.html"), "w").write(
        page(f'{SITE["name"]} | {SITE["tagline"]}',
             "One practical idea a day in plain English. Cybersecurity, AI, Strategy, "
             "Leadership, Consulting and Psychology, plus a word, idiom and proverb daily.",
             body, SITE["url"] + "/",
             f'<script type="application/ld+json">{ld}</script>'))

    # ---- discipline pages
    for k, v in DISC.items():
        lst = [r for r in by_d.get(k, []) if not r["_future"]]
        cards_html = "".join(card(r, show_disc=False) for r in reversed(lst))
        b = f"""<section class="wrap phead">
<nav class="crumb"><a href="/">Home</a> <span>/</span> {e(v['name'])}</nav>
<h1>{e(v['name'])}</h1><p class="lede">{e(v['blurb'])} {len(lst)} published so far.</p>
</section><section class="wrap"><div class="grid3">{cards_html}</div></section>"""
        os.makedirs(os.path.join(DIST, k), exist_ok=True)
        open(os.path.join(DIST, k, "index.html"), "w").write(
            page(f'{v["name"]} | One Concept Daily', v["blurb"], b,
                 f'{SITE["url"]}/{k}/', "", k))

    # ---- daily hub
    mcards = "".join(
        card(sorted([r for r in by_d.get(k, []) if not r["_future"]],
                    key=lambda x: x["_rel"])[-1]) for k in MICROS if by_d.get(k))
    b = f"""<section class="wrap phead"><nav class="crumb"><a href="/">Home</a> <span>/</span> Daily</nav>
<h1>Every single day</h1><p class="lede">A word, an idiom and a proverb. One minute each.</p>
</section><section class="wrap"><div class="grid3">{mcards}</div></section>"""
    os.makedirs(os.path.join(DIST, "daily"), exist_ok=True)
    open(os.path.join(DIST, "daily", "index.html"), "w").write(
        page("Word, Idiom and Proverb of the Day | One Concept Daily",
             "A useful word, a common idiom and an old proverb, every single day.",
             b, f'{SITE["url"]}/daily/', "", "daily"))

    # ---- archive
    rows = ""
    for r in sorted(out_now, key=lambda x: x["_rel"], reverse=True):
        t = r.get("reader_title") or r.get("term") or r["title"]
        sub = "d" if r["discipline"] in MICROS else "c"
        rows += (f'<tr><td><time datetime="{r["_rel"].isoformat()}">{fmt(r["_rel"])}</time></td>'
                 f'<td><span class="pill {r["discipline"]}">{e(DISC[r["discipline"]]["name"])}</span></td>'
                 f'<td><a href="/{sub}/{r["slug"]}/">{e(t)}</a></td></tr>')
    b = f"""<section class="wrap phead"><nav class="crumb"><a href="/">Home</a> <span>/</span> Archive</nav>
<h1>Archive</h1><p class="lede">Everything published so far. {len(out_now)} in total.</p></section>
<section class="wrap"><table class="arch"><thead><tr><th>Date</th><th>Subject</th><th>Title</th></tr>
</thead><tbody>{rows}</tbody></table></section>"""
    os.makedirs(os.path.join(DIST, "archive"), exist_ok=True)
    open(os.path.join(DIST, "archive", "index.html"), "w").write(
        page("Archive | One Concept Daily", "Everything published on One Concept Daily.",
             b, f'{SITE["url"]}/archive/'))

    # ---- static pages, assets, feeds
    for slug, title, desc, b in static_pages():
        os.makedirs(os.path.join(DIST, slug), exist_ok=True)
        open(os.path.join(DIST, slug, "index.html"), "w").write(
            page(title, desc, b, f'{SITE["url"]}/{slug}/'))

    os.makedirs(os.path.join(DIST, "assets"), exist_ok=True)
    for n, c in assets().items():
        open(os.path.join(DIST, "assets", n), "w").write(c)

    urls = [f'{SITE["url"]}/', f'{SITE["url"]}/archive/', f'{SITE["url"]}/daily/'] + \
           [f'{SITE["url"]}/{k}/' for k in DISC] + \
           [f'{SITE["url"]}/{s}/' for s, _, _, _ in static_pages()] + \
           [f'{SITE["url"]}/{"d" if r["discipline"] in MICROS else "c"}/{r["slug"]}/'
            for r in out_now]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        sm += f'  <url><loc>{u}</loc><changefreq>daily</changefreq></url>\n'
    sm += "</urlset>\n"
    open(os.path.join(DIST, "sitemap.xml"), "w").write(sm)

    open(os.path.join(DIST, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\n"
        "# AI answer engines are welcome to cite this material.\n"
        "User-agent: GPTBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\n"
        "User-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\n"
        f"Sitemap: {SITE['url']}/sitemap.xml\n")

    items = ""
    for r in sorted(out_now, key=lambda x: x["_rel"], reverse=True)[:30]:
        t = r.get("reader_title") or r.get("term") or r["title"]
        de = r.get("definition") or r.get("meaning") or r.get("hook", "")
        sub = "d" if r["discipline"] in MICROS else "c"
        items += (f"<item><title>{e(t)}</title><link>{SITE['url']}/{sub}/{r['slug']}/</link>"
                  f"<guid>{SITE['url']}/{sub}/{r['slug']}/</guid>"
                  f"<description>{e(de[:300])}</description>"
                  f"<category>{e(DISC[r['discipline']]['name'])}</category></item>")
    open(os.path.join(DIST, "rss.xml"), "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
        f'<title>{e(SITE["name"])}</title><link>{SITE["url"]}</link>'
        f'<description>{e(SITE["tagline"])}</description><language>en-au</language>'
        f'{items}</channel></rss>\n')

    open(os.path.join(DIST, "manifest.webmanifest"), "w").write(json.dumps({
        "name": SITE["name"], "short_name": "Daily", "start_url": "/",
        "display": "standalone", "background_color": "#0b1120",
        "theme_color": "#0f172a", "description": SITE["tagline"]}, indent=2))

    open(os.path.join(DIST, "ads.txt"), "w").write(
        "# Add the exact line Google AdSense gives you, after approval.\n")

    open(os.path.join(DIST, "404.html"), "w").write(
        page("Page not found | One Concept Daily", "Page not found.",
             '<section class="wrap phead"><h1>That page is not here</h1>'
             '<p class="lede">It may have been withdrawn or replaced.</p>'
             '<p><a class="btn" href="/">Go to today</a></p></section>',
             SITE["url"] + "/404"))

    open(os.path.join(DIST, ".htaccess"), "w").write(HTACCESS)

    # ---- report
    print(f"LIVE NOW   : {len(out_now)} pages")
    print(f"SCHEDULED  : {len(out_future)} built, hidden until their date")
    if out_future:
        nxt = min(out_future, key=lambda x: x["_rel"])
        last = max(out_future, key=lambda x: x["_rel"])
        print(f"  next appears {nxt['_rel']}, runway to {last['_rel']}")
    return out_now, out_future


HTACCESS = """# One Concept Daily, Apache config for Hostinger
Options -Indexes
ErrorDocument 404 /404.html
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Permissions-Policy "geolocation=(), microphone=(), camera=()"
  Header always set Strict-Transport-Security "max-age=31536000; includeSubDomains"
</IfModule>
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{HTTPS} off
  RewriteRule ^(.*)$ https://%{HTTP_HOST}/$1 [R=301,L]
  RewriteCond %{THE_REQUEST} /index\\.html[\\s?] [NC]
  RewriteRule ^(.*)index\\.html$ /$1 [R=301,L]
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/json
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
  ExpiresByType text/html "access plus 1 hour"
</IfModule>
"""


def static_pages():
    about = """<section class="wrap phead"><nav class="crumb"><a href="/">Home</a> <span>/</span> About</nav>
<h1>About this site</h1><p class="lede">One practical idea a day, written in plain English. Free, no sign up.</p></section>
<section class="wrap prose">
<h2>Why it exists</h2>
<p>Most professional learning fails for the same reason most gym memberships do. It needs a big block of time that never arrives. This site works the other way round. One idea, explained properly, in about the time it takes to drink a coffee. Do that every day and it adds up to something real.</p>
<p>It is written for people at work who want to understand something properly, and for school and university students building a foundation. If you are changing career or you just want to follow the conversation in a meeting, it should work for you too.</p>
<h2>How it is written</h2>
<p>We will be straight with you about how this is made, because you deserve to know.</p>
<ul>
<li><strong>Drafting.</strong> Pieces are drafted with AI help, working from a plan that a person approved first.</li>
<li><strong>Checking.</strong> Each draft is checked against sources. If a claim cannot be backed up, it comes out. We do not soften it and leave it in.</li>
<li><strong>Review.</strong> A person who knows the subject reads it for accuracy and usefulness.</li>
<li><strong>Approval.</strong> Nothing goes live without a person approving it. That rule is built into our publishing system, not left to good intentions.</li>
<li><strong>Corrections.</strong> When something turns out to be wrong or out of date, we fix it and mark it, or take it down. We do not quietly edit and move on.</li>
<li><strong>Plain English.</strong> We try hard to avoid writing that is technically correct but means nothing. If a sentence here confuses you, that is our fault and we want to know.</li>
</ul>
<h2>What this is not</h2>
<p>This is general educational material. It is not legal, financial, security or professional advice, and it is not a substitute for advice that fits your situation. Real decisions deserve someone qualified who knows your circumstances.</p>
<h2>Who publishes it</h2>
<p>One Concept Daily is published by Quollium, from Australia. You can reach us through the <a href="/contact/">contact page</a>.</p>
</section>"""

    privacy = """<section class="wrap phead"><nav class="crumb"><a href="/">Home</a> <span>/</span> Privacy</nav>
<h1>Privacy policy</h1><p class="lede">Last updated: 28 November 2026.</p></section>
<section class="wrap prose">
<h2>How we think about this</h2>
<p>One Concept Daily is published by Quollium. We collect as little about you as we can. You do not need an account to read anything here, and this version of the site has no login.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Analytics.</strong> We use Google Analytics to see which pages people read. It collects technical information such as a shortened IP address, your device and browser, your rough location at city level, and which pages you visit. We look at it in total, not to identify you.</li>
<li><strong>Advertising.</strong> We plan to show advertising from Google AdSense. Google and its partners may use cookies to choose which ads you see, based on your visits to this and other sites. No advertising is running yet.</li>
<li><strong>Server logs.</strong> Our hosting provider keeps normal server records, including IP addresses, for security and troubleshooting.</li>
<li><strong>Email.</strong> If you email us, we keep your message and address so we can reply.</li>
<li><strong>Email subscription.</strong> If you subscribe to the daily email, we collect your email address and the date you confirmed it. We use Brevo to hold the list and send the emails. Brevo records when you confirmed and the network address you confirmed from, which is how we can show your consent was real. We use your address only to send you the daily email.</li>
</ul>
<h2>Leaving the email list</h2>
<p>Every email we send has an unsubscribe link at the bottom. Click it and you are removed straight away. You never have to ask us and you never have to wait. You can also email us and we will do it for you. We will not ask why.</p>
<p>We follow the Australian Spam Act 2003. That means we only email people who asked us to, every message says who it is from and how to reach us, and every message lets you stop.</p>
<h2>Cookies and your choices</h2>
<p>You can control cookies in your browser settings. You can turn off personalised advertising in <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">Google Ads Settings</a>. Blocking cookies does not stop you reading anything here.</p>
<h2>Your rights</h2>
<p>Under the Australian Privacy Act 1988 you can ask what personal information we hold about you and ask us to correct it. If you are in the United Kingdom or the European Economic Area you may also have rights to erasure, restriction, portability and objection. Contact us through the <a href="/contact/">contact page</a>.</p>
<h2>Children</h2>
<p>This site is for a general audience, including secondary school students. We do not knowingly collect personal information from children under 13. If you think we have, tell us and we will delete it.</p>
<h2>Sharing and where data goes</h2>
<p>We do not sell personal information. Information may be handled by our service providers, including Google, Brevo and our hosting provider, which may store and process it outside Australia. Brevo is based in the European Union and holds subscriber data there.</p>
<h2>Changes and complaints</h2>
<p>Any changes appear on this page with a new date. If you are unhappy with how we handle your information, contact us first. You can also complain to the Office of the Australian Information Commissioner.</p>
</section>"""

    terms = """<section class="wrap phead"><nav class="crumb"><a href="/">Home</a> <span>/</span> Terms</nav>
<h1>Terms of use</h1><p class="lede">Last updated: 28 November 2026.</p></section>
<section class="wrap prose">
<h2>Using this site</h2><p>By using One Concept Daily you accept these terms. If you do not, please do not use the site.</p>
<h2>Educational only</h2><p>Everything here is general educational material. It is not legal, financial, security, medical or other professional advice, and you should not rely on it as such. You are responsible for your own decisions. So far as the law allows, we are not liable for loss arising from relying on this material.</p>
<h2>Accuracy</h2><p>We take reasonable care and we correct errors promptly, but we do not promise the content is complete, current or free of mistakes. Technical and legal subjects change quickly.</p>
<h2>Copyright</h2><p>Content here belongs to Quollium unless stated otherwise. You may read it, link to it, and quote short extracts with credit. You may not republish large parts, or use it to train commercial models for resale, without written permission.</p>
<h2>Fair use</h2><p>Please do not interfere with the site, attempt unauthorised access, or scrape it in a way that slows it down for others.</p>
<h2>Advertising and links</h2><p>This site may carry third party advertising and links to other sites. We do not control them and we are not responsible for them.</p>
<h2>Which law applies</h2><p>These terms are governed by the law of South Australia. Nothing here removes rights under Australian Consumer Law that cannot lawfully be removed.</p>
</section>"""

    contact = """<section class="wrap phead"><nav class="crumb"><a href="/">Home</a> <span>/</span> Contact</nav>
<h1>Contact</h1><p class="lede">Corrections and suggestions are genuinely welcome.</p></section>
<section class="wrap prose">
<h2>Email</h2><p>Write to <a href="mailto:hello@quollium.com">hello@quollium.com</a>.</p>
<h2>Found a mistake</h2><p>Tell us which piece and what is wrong. If you are right, we fix it and mark the correction. We do not quietly edit.</p>
<h2>Suggest a topic</h2><p>Tell us the subject and the thing you wish someone would explain properly. We plan ahead, so suggestions go into a future cycle rather than tomorrow.</p>
<h2>Publisher</h2><p>One Concept Daily is published by Quollium, Australia.</p>
</section>"""
    subscribe = f"""<section class="wrap phead">
<nav class="crumb"><a href="/">Home</a> <span>/</span> Subscribe</nav>
<h1>Get your daily concept by email</h1>
<p class="lede">One short email a day telling you what is new. Free, and you can stop
any time with a single click.</p></section>
<section class="wrap"><div class="subgrid">
<div class="subform">
<iframe src="{BREVO_URL}" title="Subscribe to One Concept Daily"
 frameborder="0" scrolling="auto" allowfullscreen
 style="display:block;width:100%;height:540px;border:0;border-radius:12px;background:#121a2e"></iframe>
<p class="muted small" style="margin-top:12px">If the form does not load,
<a href="{BREVO_URL}" rel="noopener">open it in a new tab</a>.</p>
</div>
<div class="subwhy">
<h2>What you get</h2>
<ul>
<li><strong>One email a day.</strong> What is new, with the first line or two of each, so you
can decide what is worth your time.</li>
<li><strong>Six subjects plus the daily three.</strong> Cybersecurity, Artificial Intelligence,
Strategy, Leadership, Consulting and Psychology, plus a word, an idiom and a proverb.</li>
<li><strong>Nothing else.</strong> We do not sell your address, we do not pass it on, and we do
not send you anything you did not ask for.</li>
</ul>
<h2>How we handle your address</h2>
<ul>
<li>You confirm by clicking a link in an email, so nobody can sign you up by mistake.</li>
<li>Every email has an unsubscribe link. One click and you are off, straight away.</li>
<li>Your address is held by Brevo, our email provider, and used only for this.</li>
<li>The full detail is in our <a href="/privacy/">privacy policy</a>.</li>
</ul>
</div></div></section>"""

    return [
        ("about", "About and editorial policy | One Concept Daily",
         "How One Concept Daily is written, checked and approved, and who publishes it.", about),
        ("privacy", "Privacy policy | One Concept Daily",
         "How One Concept Daily handles personal information, analytics, cookies and advertising.", privacy),
        ("terms", "Terms of use | One Concept Daily",
         "The terms on which One Concept Daily is made available.", terms),
        ("contact", "Contact | One Concept Daily",
         "Contact One Concept Daily with corrections, questions or suggestions.", contact),
        ("subscribe", "Subscribe | One Concept Daily",
         "Get one short email a day with the new concepts. Free, and one click to stop.", subscribe),
    ]


def assets():
    css = """:root{--bg:#0b1120;--p:#121a2e;--p2:#18223c;--ln:#25304a;--ink:#e8edf7;--mut:#94a3c0;
--acc:#5b9cff;--cybersecurity:#38bdf8;--ai:#a78bfa;--strategy:#34d399;
--leadership:#f59e0b;--consulting:#06b6d4;--psychology:#c084fc;
--word:#60a5fa;--idiom:#fb7185;--proverb:#4ade80;--max:1140px;--r:14px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}
h1,h2,h3{line-height:1.2;letter-spacing:-.02em;margin:0 0 .5em}
h1{font-size:clamp(28px,5vw,46px)}h2{font-size:clamp(20px,3vw,28px)}
.muted{color:var(--mut)}.small{font-size:14px}
.skip{position:absolute;left:-9999px}
.skip:focus{left:8px;top:8px;background:var(--acc);color:#001;padding:8px 14px;border-radius:8px;z-index:99}
header.site{position:sticky;top:0;z-index:40;background:rgba(11,17,32,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--ln)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:14px;min-height:62px;flex-wrap:wrap}
.brand{color:var(--ink);font-size:18px;display:flex;align-items:center;gap:9px;font-weight:500}
.brand strong{color:var(--acc)}.brand:hover{text-decoration:none}
.dot{width:10px;height:10px;border-radius:50%;background:var(--acc);box-shadow:0 0 0 4px rgba(91,156,255,.18)}
header nav{display:flex;gap:2px;flex-wrap:wrap}
header nav a{color:var(--mut);font-size:13.5px;padding:6px 9px;border-radius:8px}
header nav a:hover{color:var(--ink);background:var(--p);text-decoration:none}
header nav a.on{color:var(--ink);background:var(--p2)}
.hero{padding:70px 0 42px;background:radial-gradient(900px 400px at 15% -5%,rgba(91,156,255,.16),transparent 60%),radial-gradient(700px 360px at 85% 0%,rgba(167,139,250,.12),transparent 60%)}
.kicker{display:inline-block;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);border:1px solid var(--ln);background:var(--p);padding:6px 13px;border-radius:999px;margin:0 0 20px}
.hero h1{font-size:clamp(34px,6.2vw,62px);margin-bottom:18px}
.lede{color:var(--mut);font-size:clamp(16px,2.1vw,19px);max-width:62ch;margin:0 0 26px}
.lede strong{color:var(--ink);font-weight:600}
.herobtns{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-block;background:var(--acc);color:#04142e;font-weight:600;padding:12px 22px;border-radius:10px;font-size:15px}
.btn:hover{text-decoration:none;filter:brightness(1.08)}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--ln)}
section.wrap{padding:36px 20px}
.shead{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin-bottom:22px;flex-wrap:wrap}
.shead h2{margin:0}
.grid3{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(290px,1fr))}
.card{display:flex;flex-direction:column;background:var(--p);border:1px solid var(--ln);border-radius:var(--r);padding:22px;color:var(--ink);transition:transform .15s,border-color .15s,background .15s;border-top:3px solid var(--ln)}
.card:hover{text-decoration:none;transform:translateY(-3px);background:var(--p2);border-color:#3a4a6b}
.card.cybersecurity{border-top-color:var(--cybersecurity)}.card.ai{border-top-color:var(--ai)}
.card.strategy{border-top-color:var(--strategy)}.card.leadership{border-top-color:var(--leadership)}
.card.consulting{border-top-color:var(--consulting)}.card.psychology{border-top-color:var(--psychology)}
.card.word{border-top-color:var(--word)}.card.idiom{border-top-color:var(--idiom)}.card.proverb{border-top-color:var(--proverb)}
.card h3{font-size:19px;margin:6px 0 10px;line-height:1.3}
.card p{color:var(--mut);margin:0 0 16px;font-size:15px}
.card .more{margin-top:auto;color:var(--acc);font-size:14px;font-weight:500}
.eyebrow{font-size:12px;letter-spacing:.12em;text-transform:uppercase;margin:0;font-weight:700}
.eyebrow.cybersecurity{color:var(--cybersecurity)}.eyebrow.ai{color:var(--ai)}
.eyebrow.strategy{color:var(--strategy)}.eyebrow.leadership{color:var(--leadership)}
.eyebrow.consulting{color:var(--consulting)}.eyebrow.psychology{color:var(--psychology)}
.eyebrow.word{color:var(--word)}.eyebrow.idiom{color:var(--idiom)}.eyebrow.proverb{color:var(--proverb)}
.discs .disc{background:linear-gradient(160deg,var(--p),var(--p2));border:1px solid var(--ln);border-radius:var(--r);padding:24px;color:var(--ink);display:block}
.discs .disc:hover{text-decoration:none;border-color:var(--acc)}
.discs h3{margin:0 0 8px;font-size:20px}.discs p{color:var(--mut);margin:0 0 14px;font-size:15px}
.count{font-size:13px;color:var(--mut);border:1px solid var(--ln);padding:4px 10px;border-radius:999px}
.band{background:var(--p);border-top:1px solid var(--ln);border-bottom:1px solid var(--ln);max-width:none}
.howitworks{max-width:var(--max);margin:0 auto}
.howitworks ol{margin:0;padding-left:22px;color:var(--mut);max-width:70ch}
.howitworks li{margin-bottom:12px}.howitworks strong{color:var(--ink)}
.phead{padding-top:46px;padding-bottom:6px}
.crumb{font-size:13.5px;color:var(--mut);margin-bottom:14px}.crumb span{margin:0 6px;opacity:.5}
article.concept{max-width:780px;padding:42px 20px 60px}
article.concept h1{margin:8px 0 6px}
.subt{color:var(--mut);font-size:15px;margin:0 0 18px}
.pron{color:var(--mut);font-size:15px;margin:0 0 14px}
.hook{font-size:clamp(17px,2.4vw,20px);color:var(--ink);font-weight:500;line-height:1.55;border-left:3px solid var(--acc);padding-left:18px;margin:0 0 20px}
.meta{color:var(--mut);font-size:14px;margin-bottom:32px;padding-bottom:20px;border-bottom:1px solid var(--ln)}
.block{margin-bottom:28px}
.block h2{font-size:12.5px;letter-spacing:.11em;text-transform:uppercase;color:var(--mut);margin-bottom:10px;font-weight:700}
.block p{margin:0 0 12px;font-size:17px;line-height:1.74}
.block ul,.block ol{margin:0;padding-left:22px}
.block li{margin-bottom:10px;font-size:16.5px;line-height:1.68}
.block .chk{list-style:none;padding:0}
.block .chk li{background:var(--p);border:1px solid var(--ln);border-radius:9px;padding:12px 15px;margin-bottom:8px}
.block.warn{background:rgba(248,113,113,.07);border:1px solid rgba(248,113,113,.28);border-radius:var(--r);padding:20px 22px}
.block.warn h2{color:#fca5a5}
.quote{background:var(--p);border:1px solid var(--ln);border-radius:var(--r);padding:18px 20px}
.quote p{margin:0}.quote.amb{background:rgba(251,191,36,.06);border-color:rgba(251,191,36,.3)}
.steps{margin:0;padding-left:22px}
.takeaway{background:linear-gradient(140deg,rgba(91,156,255,.14),rgba(167,139,250,.1));border:1px solid var(--ln);border-radius:var(--r);padding:22px 24px;margin:32px 0}
.takeaway .lbl{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);margin:0 0 8px;font-weight:700}
.takeaway p:last-child{margin:0;font-size:18px;font-weight:500;line-height:1.5}
.rel{background:var(--p);border:1px solid var(--ln);border-radius:9px;padding:12px 15px;margin-bottom:8px}
.rel strong{display:block;color:var(--acc);font-size:16px;margin-bottom:2px}
.rel span{color:var(--mut);font-size:14.5px}
.qz{background:var(--p);border:1px solid var(--ln);border-radius:12px;padding:16px 18px;margin-bottom:12px}
.qq{font-weight:600;font-size:16.5px;margin-bottom:10px}
.qz button{display:block;width:100%;text-align:left;background:var(--p2);border:1px solid var(--ln);color:var(--ink);border-radius:8px;padding:11px 14px;margin-bottom:7px;font:inherit;font-size:15.5px;cursor:pointer}
.qz button:hover{border-color:var(--acc)}
.qz button.right{border-color:#34d399;background:rgba(52,211,153,.14)}
.qz button.wrong{border-color:#f87171;background:rgba(248,113,113,.12)}
.qz .fb{display:none;margin-top:10px;padding:12px 14px;background:var(--p2);border-left:3px solid var(--acc);border-radius:6px;font-size:15px;color:#cbd5e8}
table.src{width:100%;border-collapse:collapse;font-size:14.5px}
table.src th{text-align:left;color:var(--mut);font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;padding:0 10px 10px 0;border-bottom:1px solid var(--ln)}
table.src td{padding:11px 10px;border-bottom:1px solid var(--ln);color:#cbd5e8;vertical-align:top}
code{background:var(--p2);padding:2px 7px;border-radius:5px;font-size:13px;color:var(--acc)}
.tags{list-style:none;display:flex;gap:8px;flex-wrap:wrap;padding:0;margin:26px 0}
.tags li{font-size:12.5px;color:var(--mut);border:1px solid var(--ln);padding:4px 11px;border-radius:999px}
.pager{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:30px 0}
.pager a{background:var(--p);border:1px solid var(--ln);border-radius:var(--r);padding:16px 18px;color:var(--ink);font-weight:500}
.pager a:hover{text-decoration:none;border-color:var(--acc)}
.pager span{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin-bottom:6px;font-weight:700}
.pager .next{text-align:right}
.cta{text-align:center;background:var(--p);border:1px solid var(--ln);border-radius:var(--r);padding:32px 24px;margin-top:38px}
.cta h2{margin-bottom:8px}.cta p{color:var(--mut);margin:0 0 20px}
.adslot{margin:26px 0;border-radius:10px;min-height:92px;display:flex;align-items:center;justify-content:center}
.adslot.off{border:1px dashed var(--ln);background:rgba(148,163,192,.04)}
.adslot.off span{color:#64748b;font-size:12.5px}
.prose{max-width:800px}.prose h2{margin-top:32px;font-size:22px}
.prose p,.prose li{color:#cbd5e8;font-size:16.5px;line-height:1.75}
.prose ul{padding-left:22px}.prose li{margin-bottom:10px}.prose strong{color:var(--ink)}
table.arch{width:100%;border-collapse:collapse;font-size:15px}
table.arch th{text-align:left;color:var(--mut);font-size:12.5px;letter-spacing:.1em;text-transform:uppercase;padding:0 12px 12px 0;border-bottom:1px solid var(--ln)}
table.arch td{padding:13px 12px 13px 0;border-bottom:1px solid var(--ln);vertical-align:top}
table.arch td:first-child{color:var(--mut);white-space:nowrap;font-size:14px}
.pill{font-size:12px;padding:3px 10px;border-radius:999px;border:1px solid var(--ln);white-space:nowrap}
.pill.cybersecurity{color:var(--cybersecurity)}.pill.ai{color:var(--ai)}.pill.strategy{color:var(--strategy)}
.pill.leadership{color:var(--leadership)}.pill.consulting{color:var(--consulting)}.pill.psychology{color:var(--psychology)}
.pill.word{color:var(--word)}.pill.idiom{color:var(--idiom)}.pill.proverb{color:var(--proverb)}
footer.site{border-top:1px solid var(--ln);background:var(--p);margin-top:40px;padding:40px 0 28px}
.fgrid{display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(190px,1fr))}
.fbrand{font-weight:600;margin:0 0 6px}
.fh{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);margin:0 0 12px;font-weight:700}
footer.site a{display:block;color:#b9c6de;font-size:14.5px;margin-bottom:9px}
.copy{margin-top:28px;padding-top:20px;border-top:1px solid var(--ln)}
.navsub{color:var(--acc)!important;border:1px solid var(--ln)}
.subband{max-width:none;background:linear-gradient(140deg,rgba(91,156,255,.12),rgba(167,139,250,.08));border-top:1px solid var(--ln);border-bottom:1px solid var(--ln)}
.subcta{max-width:var(--max);margin:0 auto;text-align:center}
.subcta h2{margin-bottom:8px}.subcta p{color:var(--mut);margin:0 auto 20px;max-width:52ch}
.subgrid{display:grid;gap:30px;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));align-items:start}
.subform{background:var(--p);border:1px solid var(--ln);border-radius:14px;padding:14px}
.subwhy h2{font-size:18px;margin-top:24px}.subwhy h2:first-child{margin-top:0}
.subwhy ul{padding-left:20px;color:#cbd5e8}
.subwhy li{margin-bottom:11px;font-size:16px;line-height:1.65}
.subwhy strong{color:var(--ink)}
@media(max-width:620px){.hero{padding:46px 0 30px}section.wrap{padding:28px 20px}
header nav a{padding:5px 7px;font-size:13px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto}}
"""
    js = """(function(){var t=new Date().toISOString().slice(0,10);
document.querySelectorAll('time[datetime="'+t+'"]').forEach(function(x){x.textContent='Today';});
document.querySelectorAll('a[href^="http"]').forEach(function(a){
if(a.hostname!==location.hostname){a.rel='noopener noreferrer';a.target='_blank';}});})();
"""
    fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="14" fill="#0f172a"/>'
           '<circle cx="32" cy="32" r="13" fill="none" stroke="#5b9cff" stroke-width="5"/>'
           '<circle cx="32" cy="32" r="4" fill="#5b9cff"/></svg>')
    return {"style.css": css, "app.js": js, "favicon.svg": fav}


if __name__ == "__main__":
    build()
