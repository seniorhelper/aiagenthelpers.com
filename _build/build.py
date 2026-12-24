#!/usr/bin/env python3
"""Builds aiagenthelpers.com. Run: python _build/build.py   (writer files: _build/content, house pages: _build/pages.py)"""
import json, re, html, hashlib, pathlib, base64
from pages import HOME, HOUSE, HUBS, CHECKUP

ROOT = pathlib.Path(__file__).resolve().parent.parent
B = "https://aiagenthelpers.com"
GA = (ROOT / "_build/ga4-id.txt").read_text().strip() if (ROOT / "_build/ga4-id.txt").exists() else ""
PUB, MOD = "2026-12-22", "2026-12-22"
NICE = "December 22, 2026"
TEL = '<a href="tel:+18004818638">1-800-481-8638</a>'
esc = lambda s: html.escape(str(s), quote=True)
strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
asset = lambda p: f"/{p}?v=" + hashlib.sha256((ROOT / p).read_bytes()).hexdigest()[:8]

LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="19" y="0" width="10" height="11" fill="#1d4ed8"/><rect x="4" y="8" width="40" height="38" rx="10" fill="#10203a"/>'
        '<rect x="9" y="15" width="30" height="21" rx="7" fill="#ffc531"/><circle cx="18" cy="23" r="2.6" fill="#10203a"/><circle cx="30" cy="23" r="2.6" fill="#10203a"/>'
        '<path d="M18 29q6 5 12 0" fill="none" stroke="#10203a" stroke-width="2.4" stroke-linecap="round"/><rect x="16" y="39" width="16" height="3" rx="1.5" fill="#fff"/></svg>')

HELP = [("/ai-agent-setup/", "Set up an AI agent"), ("/ai-agent-support/", "Fix an agent that misbehaves"), ("/managed-ai-agents/", "Ongoing agent care"),
        ("/ai-agent-security/", "Lock down an agent"), ("/ai-agent-integration/", "Connect your tools"), ("/ai-agent-training/", "Train agents and staff"),
        ("/ai-receptionist-for-small-business/", "AI receptionist help"), ("/ai-automation-services/", "Zapier, Make and n8n help"), ("/openclaw-setup/", "OpenClaw setup")]
IND = [("/industries/ai-for-hvac-companies/", "HVAC companies"), ("/industries/ai-for-law-firms/", "Law firms"), ("/industries/ai-for-accountants/", "Accountants"),
       ("/industries/ai-for-insurance-agents/", "Insurance agents"), ("/industries/ai-agents-for-real-estate/", "Real estate"), ("/industries/ai-for-dentists/", "Dentists")]

GA_INLINE = ("window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','%s');" % GA) if GA else ""
CSP = ("default-src 'none'; script-src 'self' https://www.googletagmanager.com" + (" 'sha256-%s'" % base64.b64encode(hashlib.sha256(GA_INLINE.encode()).digest()).decode() if GA else "") +
       "; style-src 'self'; font-src 'self'; img-src 'self' data: https://*.google-analytics.com https://*.googletagmanager.com; "
       "connect-src 'self' https://clients.eyetoad.com https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com; form-action 'self'; base-uri 'none'; manifest-src 'self'; upgrade-insecure-requests")

ORG = {"@type": "ProfessionalService", "@id": B + "/#org", "name": "AI Agent Helpers", "url": B + "/", "logo": B + "/assets/img/icon-512.png", "image": B + "/assets/img/og.png",
       "telephone": "+1-800-481-8638", "description": "Hands-on help for small businesses with AI agents: setup, repair, integration, security and ongoing care.",
       "address": {"@type": "PostalAddress", "streetAddress": "1001 Bannock St #660", "addressLocality": "Denver", "addressRegion": "CO", "postalCode": "80204", "addressCountry": "US"},
       "areaServed": {"@type": "Country", "name": "United States"}, "parentOrganization": {"@type": "Organization", "name": "Eye To Ad Media", "url": "https://eyetoad.com/", "foundingDate": "2012"}}


def form(topic, h, p, fid="plan-form"):
    return f'''<section class="lead-sec" id="plan"><div class="wrap split"><div><h2>{esc(h)}</h2><p>{esc(p)}</p>
<ul class="check"><li>Free agent plan, no card needed</li><li>Any price is put in writing before work begins</li><li>Works for agents we did not build</li></ul>
<p>Rather talk? Call {TEL}.</p></div>
<form class="form" id="{fid}" data-lead method="post" action="/contact/"><div class="f2"><div class="fld"><label for="n">Your name</label><input id="n" name="Your name" autocomplete="name" required maxlength="80"></div>
<div class="fld"><label for="b">Business</label><input id="b" name="Business" autocomplete="organization" maxlength="100"></div>
<div class="fld"><label for="ph">Phone</label><input id="ph" name="Phone" type="tel" autocomplete="tel" required maxlength="25"></div>
<div class="fld"><label for="em">Email</label><input id="em" name="Email" type="email" autocomplete="email" required maxlength="120"></div></div>
<div class="fld"><label for="st">Where are you with AI agents?</label><select id="st" name="Agent status" required><option value="">Choose one</option><option>I don't have one yet</option><option>I have one and it is not working right</option><option>It works, I want it looked after</option><option>I need advice first</option></select></div>
<div class="fld"><label for="ms">What do you want help with?</label><textarea id="ms" name="Message" maxlength="2000" required></textarea></div>
<div class="hp" aria-hidden="true"><label>Leave this empty<input name="_honey" tabindex="-1" autocomplete="off"></label></div>
<input type="hidden" name="Topic" value="{esc(topic)}"><input type="hidden" name="_subject" value="New lead - AI Agent Helpers: {esc(topic)}">
<button class="btn sun" type="submit">Get my free agent plan</button><p class="err" role="alert"></p>
<p class="fine">By sending this you agree that Eye To Ad Media may call or email you about your request. No passwords or customer records, please. <a href="/privacy/">Privacy</a></p></form></div></section>'''


def header(path):
    li = lambda L: "".join(f'<a href="{u}"{" aria-current=page" if u == path else ""}>{t}</a>' for u, t in L)
    return f'''<a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap"><a class="logo" href="/">{LOGO}AI Agent Helpers</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav">Menu</button><nav class="nav" id="nav" aria-label="Main">
<details><summary>Get help</summary><div class="drop">{li(HELP)}</div></details><details><summary>Your industry</summary><div class="drop">{li(IND)}</div></details>
{li([("/guides/", "Guides"), ("/ai-agent-cost/", "Cost"), ("/ai-agent-checkup/", "Free checkup"), ("/about/", "About")])}<a class="btn sun" href="tel:+18004818638">1-800-481-8638</a></nav></div></header>'''


def footer():
    li = lambda L: "<ul>" + "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in L) + "</ul>"
    return f'''<footer><div class="wrap"><div class="fg"><div><h2>AI Agent Helpers</h2><p>People who set up, fix and look after AI agents for small businesses. A service of <a href="https://eyetoad.com/" rel="nofollow">Eye To Ad Media</a>, in Denver since 2012.</p><p>1001 Bannock St #660<br>Denver, CO 80204<br>{TEL}</p></div>
<div><h2>Get help</h2>{li(HELP[:6])}</div><div><h2>Learn</h2>{li([("/guides/", "All guides"), ("/industries/", "Help by industry"), ("/ai-consultant-for-small-business/", "Talk to a consultant"), ("/ai-agent-cost/", "What it costs"), ("/guides/ai-policy-template/", "AI policy template")])}</div>
<div><h2>Company</h2>{li([("/about/", "About us"), ("/contact/", "Contact"), ("/privacy/", "Privacy"), ("/terms/", "Terms"), ("/ai-agent-checkup/", "Free agent checkup")])}</div></div>
<p class="legal">© 2026 Eye To Ad Media. Product names belong to their owners. We are independent and not affiliated with the makers of the tools we help with.</p></div></footer>
<div class="callbar"><a class="btn" href="tel:+18004818638">Call us</a><a class="btn sun" href="#plan">Free plan</a></div>'''


def page(path, title, desc, body, graph=(), cls="page", noindex=False, extra=""):
    url = B + path
    ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script><script>{GA_INLINE}</script>') if GA else ""
    ld = json.dumps({"@context": "https://schema.org", "@graph": [ORG, {"@type": "WebSite", "@id": B + "/#site", "url": B + "/", "name": "AI Agent Helpers", "publisher": {"@id": B + "/#org"}}, *graph]}, ensure_ascii=False).replace("</", "<\\/")
    robots = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}"><meta name="robots" content="index,follow,max-image-preview:large">'
    foot = footer() if 'id="plan"' in body else footer().replace('href="#plan"', 'href="/contact/#plan"')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{CSP}"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{robots}
<meta name="referrer" content="strict-origin-when-cross-origin"><meta name="theme-color" content="#ffc531"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/img/icon-180.png"><link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website"><meta property="og:site_name" content="AI Agent Helpers"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{B}/assets/img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="AI Agent Helpers: setup, repair and care for AI agents"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{asset('assets/css/site.css')}"><script src="{asset('assets/js/site.js')}" defer></script>{ga}
<script type="application/ld+json">{ld}</script><script src="/install.js" defer></script></head><body class="{cls}">{header(path)}<main id="main">{body}</main>{foot}{extra}</body></html>
'''


def crumbs(items):
    li = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' if u else f'<li aria-current="page">{esc(t)}</li>' for t, u in items)
    return f'<nav class="crumb" aria-label="Breadcrumb"><ol>{li}</ol></nav>'


def crumb_ld(items, path):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": B + (u or path)} for i, (t, u) in enumerate(items)]}


def article(d, body):
    hub = {"industry": ("Industries", "/industries/"), "guide": ("Guides", "/guides/")}.get(d["type"])
    cr = [("Home", "/")] + ([hub] if hub else []) + [(d["crumb"], None)]
    ids = []
    def h2(m):
        t = strip(m[1]); i = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:50]; ids.append((i, t)); return f'<h2 id="{i}">{m[1]}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", h2, body, flags=re.S)
    body = body.replace('<div class="tbl">', '<div class="tbl" tabindex="0" role="region" aria-label="Table, scrolls sideways">')
    faq = '<section class="faq"><h2 id="faq">Common questions</h2>' + "".join(f'<details><summary>{esc(q["q"])}</summary><p>{q["a"]}</p></details>' for q in d["faqs"]) + "</section>"
    toc = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in ids)
    rel = "".join(f'<div class="card"><h3><a href="{u}">{esc(t)}</a></h3><p>{esc(w)}</p></div>' for u, t, w in d["related"])
    out = f'''<div class="hero"><div class="wrap">{crumbs(cr)}<h1>{esc(d["h1"])}</h1><p class="lead">{esc(d["answer"])}</p><div class="acts"><a class="btn" href="#plan">Get a free agent plan</a><a class="btn line" href="tel:+18004818638">Call 1-800-481-8638</a></div><p class="by">By the <a href="/about/">AI Agent Helpers team</a> · Published and checked <time datetime="{MOD}">{NICE}</time></p></div></div>
<div class="wrap cols"><article class="art">{body}{faq}<section><h2>Read next</h2><div class="cards">{rel}</div></section><p class="author"><strong>Who wrote this:</strong> the AI Agent Helpers team at Eye To Ad Media, a Denver company that has built websites, marketing and software for small businesses since 2012. Spot something out of date? <a href="/contact/">Tell us</a>.</p></article>
<aside class="side" aria-label="On this page"><div class="box"><h2>On this page</h2><ul>{toc}<li><a href="#faq">Common questions</a></li></ul></div><div class="box y"><h2>Not sure what's wrong?</h2><p>Answer 8 questions and see what to fix first.</p><p><a class="btn" href="/ai-agent-checkup/">Free agent checkup</a></p></div></aside></div>
{form(d["topic"], d["cta_h"], d["cta_p"])}'''
    url = B + d["path"]
    g = [crumb_ld(cr, d["path"]), {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": strip(q["a"])}} for q in d["faqs"]]}]
    if d["type"] == "guide":
        g.append({"@type": "BlogPosting", "headline": d["h1"], "description": d["desc"], "image": B + "/assets/img/og.png", "datePublished": PUB, "dateModified": MOD, "author": {"@type": "Organization", "name": "AI Agent Helpers", "url": B + "/about/"}, "publisher": {"@id": B + "/#org"}, "mainEntityOfPage": url})
    else:
        g.append({"@type": "Service", "name": d.get("service") or d["crumb"], "description": d["desc"], "url": url, "provider": {"@id": B + "/#org"}, "areaServed": {"@type": "Country", "name": "United States"}, "serviceType": d.get("service") or d["crumb"]})
    return page(d["path"], d["title"], d["desc"], out, g)


def write(path, s):
    p = ROOT / path.strip("/") / "index.html" if path.endswith("/") else ROOT / path.strip("/")
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding="utf8", newline="\n")


docs = {}
for f in sorted((ROOT / "_build/content").glob("*.html")):
    s = f.read_text(encoding="utf8"); m = re.match(r"\s*<!--meta\s*([\s\S]*?)-->", s); d = json.loads(m[1]); docs[d["path"]] = d
    write(d["path"], article(d, s[m.end():].strip()))

write("/", page("/", HOME["title"], HOME["desc"], HOME["body"].replace("{{FORM}}", form(HOME["topic"], HOME["cta_h"], HOME["cta_p"])),
      [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in HOME["faqs"]]}], cls="home"))

for h in HUBS:
    cr = [("Home", "/"), (h["crumb"], None)]
    L = [d for d in docs.values() if d["type"] == h["type"]]
    L.sort(key=lambda d: h["order"].index(d["path"].strip("/").split("/")[-1]) if d["path"].strip("/").split("/")[-1] in h["order"] else 99)
    rows = "".join(f'<li><a href="{d["path"]}"><b>{esc(d["crumb"])}</b><span>{esc(d["desc"])}</span><i aria-hidden="true">→</i></a></li>' for d in L)
    b = f'<div class="hero"><div class="wrap">{crumbs(cr)}<h1>{esc(h["h1"])}</h1><p class="lead">{esc(h["lead"])}</p></div></div><section class="sec"><div class="wrap"><h2 class="vh">{esc(h["crumb"])}</h2><ul class="tasks">{rows}</ul></div></section><section class="sec soft"><div class="wrap">{h["more"]}</div></section>' + form(h["topic"], h["cta_h"], h["cta_p"])
    write(h["path"], page(h["path"], h["title"], h["desc"], b, [crumb_ld(cr, h["path"]), {"@type": "CollectionPage", "name": h["h1"], "url": B + h["path"], "hasPart": [{"@type": "WebPage", "name": d["h1"], "url": B + d["path"]} for d in L]}]))

for h in HOUSE:
    cr = [("Home", "/"), (h["crumb"], None)]
    b = f'<div class="hero"><div class="wrap">{crumbs(cr)}<h1>{esc(h["h1"])}</h1><p class="lead">{esc(h["lead"])}</p></div></div>' + h["body"]
    if h.get("form"): b += form(*h["form"])
    g = [crumb_ld(cr, h["path"])] + h.get("ld", [])
    extra = f'<script type="application/json" id="checkup-data">{json.dumps(CHECKUP, ensure_ascii=False)}</script>' if h.get("checkup") else ""
    write(h["path"], page(h["path"], h["title"], h["desc"], b, g, extra=extra))

write("404.html", page("/404", "Page not found | AI Agent Helpers", "That page is not here.", '<div class="hero"><div class="wrap"><h1>This page didn\'t report for work.</h1><p class="lead">The link may be old. Pick a place to go next.</p><div class="acts"><a class="btn" href="/">Home</a><a class="btn line" href="/guides/">Guides</a><a class="btn line" href="/contact/">Contact</a></div></div></div>', noindex=True))

urls = ["/"] + [d["path"] for d in docs.values()] + [h["path"] for h in HUBS] + [h["path"] for h in HOUSE]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{B}{u}</loc><lastmod>{MOD}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {B}/sitemap.xml\n")
sec = lambda t: "".join(f"- [{d['crumb']}]({B}{d['path']}): {d['desc']}\n" for d in docs.values() if d["type"] == t)
write("llms.txt", f"# AI Agent Helpers\n\n> Hands-on help for US small businesses with AI agents: setup, repair, integration, security, training and ongoing care, including agents someone else built. A service of Eye To Ad Media, Denver, Colorado, since 2012. Phone 1-800-481-8638.\n\n## Services\n{sec('service')}\n## By industry\n{sec('industry')}\n## Guides\n{sec('guide')}\n## Tools and contact\n- [Free AI agent checkup]({B}/ai-agent-checkup/): eight questions, a score and what to fix first.\n- [Contact]({B}/contact/): ask for a free agent plan.\n- [Cost]({B}/ai-agent-cost/): published starting prices.\n")
write("site.webmanifest", json.dumps({"name": "AI Agent Helpers", "short_name": "Agent Helpers", "start_url": "/", "display": "browser", "background_color": "#ffffff", "theme_color": "#ffc531", "icons": [{"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}))
write("favicon.svg", LOGO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""))
write("CNAME", "aiagenthelpers.com\n"); write("_config.yml", "include: [.well-known]\nexclude: [README.md]\n"); write("googleadb17462a109b3ca.html", "google-site-verification: googleadb17462a109b3ca.html")
write(".well-known/security.txt", f"Contact: tel:+1-800-481-8638\nContact: {B}/contact/\nExpires: 2027-12-22T00:00:00Z\nCanonical: {B}/.well-known/security.txt\n")
print(f"{len(urls)} pages, {len(docs)} from writers, GA {GA or 'MISSING'}")
