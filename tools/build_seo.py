#!/usr/bin/env python3
"""Build the SEO parts of the site.

index.html is the source page (English URL). This script:
  - writes the <head> SEO block (title, description, canonical, hreflang,
    Open Graph, Twitter, favicon, JSON-LD) between <!-- SEO:HEAD --> markers,
  - writes ar/index.html: the same page served at /ar/ in Arabic, so Google
    can index the Arabic version under its own URL,
  - writes sitemap.xml and robots.txt.

Run it after every edit to index.html:  python3 tools/build_seo.py
Change BASE if the site moves to a custom domain.
"""
import html
import json
import os
import re
from datetime import date

BASE = "https://mrsohib.github.io/alkalim-academy/"
WA = "201044263925"
INDEXNOW_KEY = "af237d523393d35a98561014df8899cd"  # key file af237d523393d35a98561014df8899cd.txt is published at the site root for IndexNow (Bing, Yandex)
EMAIL = "alkalimaltayyeb@gmail.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

META = {
    "en": {
        "url": BASE,
        "title": "Online Quran Classes for Kids & Adults | Al Kalim Altayyeb Academy",
        "description": "Live one-to-one online Quran, Tajweed, Arabic and Islamic Studies "
                       "classes for kids and adults in the UK, the US and worldwide, explained in English "
                       "at times that suit your time zone. Book a free trial class on WhatsApp.",
        "og_title": "Al Kalim Altayyeb Academy | Online Quran & Arabic Classes",
        "og_description": "Live one-to-one Quran, Tajweed, Arabic and Islamic Studies classes "
                          "for kids and adults. Book a free trial class on WhatsApp.",
        "locale": "en_US", "alt_locale": "ar_AR",
        "wa_text": "Assalamu alaikum, I'd like to book a free trial class at Al Kalim Altayyeb Academy.",
        "name": "Al Kalim Altayyeb Academy",
    },
    "ar": {
        "url": BASE + "ar/",
        "title": "تعليم القرآن الكريم أونلاين للأطفال والكبار | أكاديمية الكلم الطيب",
        "description": "حصص مباشرة فردية أونلاين في القرآن الكريم والتجويد واللغة العربية "
                       "والدراسات الإسلامية لغير الناطقين بالعربية، للأطفال والكبار في بريطانيا وأمريكا "
                       "وكل العالم، بمواعيد تناسب توقيت بلدك. احجز حصة تجريبية مجانية عبر واتساب.",
        "og_title": "أكاديمية الكلم الطيب | تعليم القرآن والعربية أونلاين",
        "og_description": "حصص قرآن وتجويد ولغة عربية ودراسات إسلامية مباشرة وفردية للأطفال "
                          "والكبار. احجز حصتك التجريبية المجانية عبر واتساب.",
        "locale": "ar_AR", "alt_locale": "en_US",
        "wa_text": "السلام عليكم، أريد حجز حصة تجريبية مجانية في أكاديمية الكلم الطيب.",
        "name": "أكاديمية الكلم الطيب",
    },
}


def text(fragment):
    """Plain text of an HTML fragment."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def span(fragment, lang):
    m = re.search(r'<span class="%s">(.*?)</span>(?=<span class="%s">|$)' % (lang, "ar" if lang == "en" else "en"),
                  fragment, re.S)
    if m:
        return text(m.group(1))
    m = re.search(r'<span class="%s">(.*?)</span>' % lang, fragment, re.S)
    return text(m.group(1)) if m else text(fragment)


def faq(src, lang):
    items = []
    for q, a in re.findall(r"<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>", src, re.S):
        items.append({"@type": "Question", "name": span(q, lang),
                      "acceptedAnswer": {"@type": "Answer", "text": span(a, lang)}})
    return items


def programs(src, lang, page_url=None, with_ids=False):
    tabs = dict(re.findall(r'data-prog="(\w+)">(.*?)</button>', src, re.S))
    out = []
    for pid, body in re.findall(r'<div class="ppanel"[^>]*id="p-(\w+)"[^>]*>(.*?)</p></div>(?=\s*(?:<div class="ppanel"|\n|</div>))', src, re.S):
        sub = re.search(r'<p class="psub">(.*?)</p>', body, re.S)
        tip = re.search(r'<p class="tip">(.*)', body, re.S)
        offers = []
        for tier in re.findall(r'<div class="tier[^"]*">(.*?)</div>(?=<div class="tier|</div>)', body, re.S):
            name = re.search(r"<b>(.*?)</b>", tier, re.S)
            price = re.search(r'<div class="price">\$(\d+)', tier)
            details = re.findall(r'<span class="d">(.*?)</span>(?=<span class="d">|$)', tier, re.S)
            if not (name and price):
                continue
            offers.append({"@type": "Offer", "name": span(name.group(1), lang),
                           "description": ", ".join(span(d, lang) for d in details),
                           "price": price.group(1), "priceCurrency": "USD", "category": "Subscription",
                           "url": (page_url or META[lang]["url"]) + "#pricing"})
        title = span(tabs.get(pid, ""), lang)
        if sub:
            title += " (" + span(sub.group(1), lang) + ")"
        out.append((pid, {"@type": "Course", "name": title,
                    "description": span(tip.group(1), lang) if tip else title,
                    "inLanguage": ["en", "ar"],
                    "provider": {"@id": BASE + "#org"},
                    "offers": offers,
                    "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online"}}))
    return out if with_ids else [c for _, c in out]


def org_node(m):
    return {"@type": "EducationalOrganization", "@id": BASE + "#org",
           "name": META["en"]["name"], "alternateName": META["ar"]["name"],
           "url": BASE, "logo": BASE + "favicon.svg", "image": BASE + "og.png",
           "email": EMAIL, "telephone": "+" + WA,
           "description": m["description"],
           "areaServed": [{"@type": "Country", "name": "United Kingdom"}, {"@type": "Country", "name": "United States"}, "Worldwide"],
           "knowsLanguage": ["en", "ar"],
           "contactPoint": {"@type": "ContactPoint", "contactType": "admissions",
                            "telephone": "+" + WA, "email": EMAIL,
                            "url": "https://wa.me/" + WA,
                            "availableLanguage": ["English", "Arabic"]}}


def jsonld(src, lang):
    m = META[lang]
    org = org_node(m)
    page = {"@type": "WebPage", "@id": m["url"], "url": m["url"], "name": m["title"],
            "inLanguage": lang, "isPartOf": {"@type": "WebSite", "@id": BASE + "#site", "url": BASE,
                                             "name": META["en"]["name"]},
            "about": {"@id": BASE + "#org"}}
    graph = [org, page] + programs(src, lang)
    q = faq(src, lang)
    if q:
        graph.append({"@type": "FAQPage", "@id": m["url"] + "#faq", "mainEntity": q})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def head(src, lang, prefix, m=None, alt=None, ld=None):
    m = m or META[lang]
    alt = alt or {"en": META["en"]["url"], "ar": META["ar"]["url"]}
    ld = ld if ld is not None else jsonld(src, lang)
    e = lambda v: html.escape(v, quote=True)
    lines = [
        "<!-- SEO:HEAD -->",
        "<title>%s</title>" % e(m["title"]),
        '<meta name="description" content="%s">' % e(m["description"]),
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        '<meta name="google-site-verification" content="Y7rbpSiADnckawcOcLGCCWLr0tKd6bc39OGUkcadUI4">',
        '<link rel="canonical" href="%s">' % m["url"],
        '<link rel="alternate" hreflang="en" href="%s">' % alt["en"],
        '<link rel="alternate" hreflang="ar" href="%s">' % alt["ar"],
        '<link rel="alternate" hreflang="x-default" href="%s">' % alt["en"],
        '<link rel="icon" href="%sfavicon.svg" type="image/svg+xml">' % prefix,
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="%s">' % e(m["name"]),
        '<meta property="og:locale" content="%s">' % m["locale"],
        '<meta property="og:locale:alternate" content="%s">' % m["alt_locale"],
        '<meta property="og:title" content="%s">' % e(m["og_title"]),
        '<meta property="og:description" content="%s">' % e(m["og_description"]),
        '<meta property="og:url" content="%s">' % m["url"],
        '<meta property="og:image" content="%sog.png">' % BASE,
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="%s">' % e(m["og_title"]),
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % e(m["og_title"]),
        '<meta name="twitter:description" content="%s">' % e(m["og_description"]),
        '<meta name="twitter:image" content="%sog.png">' % BASE,
        '<script type="application/ld+json">\n%s\n</script>' % ld.replace("</", "<\\/"),
        "<!-- /SEO:HEAD -->",
    ]
    return "\n".join(lines)


def js_consts(metas=None):
    metas = metas or META
    titles = {k: v["title"] for k, v in metas.items()}
    wa = {k: v["wa_text"] for k, v in metas.items()}
    return "/*SEO:JS*/ const TITLES = %s, WA_TEXT = %s;" % (
        json.dumps(titles, ensure_ascii=False), json.dumps(wa, ensure_ascii=False))


def build(src, lang):
    prefix = "" if lang == "en" else "../"
    out = re.sub(r"<!-- SEO:HEAD -->.*?<!-- /SEO:HEAD -->", lambda _: head(src, lang, prefix), src, flags=re.S)
    out = re.sub(r"/\*SEO:JS\*/[^\n]*", lambda _: js_consts(), out)
    wa_href = 'data-wa href="https://wa.me/%s?text=%s"' % (WA, html.escape(
        __import__("urllib.parse").parse.quote(META[lang]["wa_text"]), quote=True))
    out = re.sub(r'data-wa href="[^"]*"', lambda _: wa_href, out)
    if lang == "ar":
        out = re.sub(r'<html[^>]*>', '<html lang="ar" dir="rtl" data-page-lang="ar">', out, count=1)
        out = out.replace('href="privacy.html"', 'href="../privacy.html"')
    else:
        out = re.sub(r'<html[^>]*>', '<html lang="en" dir="ltr">', out, count=1)
    return out


# ---------------------------------------------------------------- program pages
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from program_pages import PAGES  # noqa: E402

LINKS_RE = re.compile(r"<!--LINKS-->.*?<!--/LINKS-->", re.S)


def both(en, ar):
    e = html.escape
    return '<span class="en">%s</span><span class="ar">%s</span>' % (e(en), e(ar))


def page_url(lang, slug):
    return BASE + ("ar/" if lang == "ar" else "") + slug + "/"


def footer_links(prog_prefix, other_lang_href, lang):
    """Links to every program page and to the other language, for the footer."""
    parts = ['<a href="%s%s/">%s</a>' % (prog_prefix, p["slug"], both(p["en"]["link"], p["ar"]["link"]))
             for p in PAGES]
    if lang == "en":
        parts.append('<a href="%s" hreflang="ar" lang="ar">العربية</a>' % other_lang_href)
    else:
        parts.append('<a href="%s" hreflang="en" lang="en">English</a>' % other_lang_href)
    return "<!--LINKS-->" + " · ".join(parts) + "<!--/LINKS-->"


def set_links(out, prog_prefix, other_lang_href, lang):
    return LINKS_RE.sub(lambda _: footer_links(prog_prefix, other_lang_href, lang), out)


def program_section(src, page, sib):
    en, ar = page["en"], page["ar"]
    about = re.search(r'<section class="band paper" id="about">.*?</section>', src, re.S).group(0)
    others = " · ".join('<a href="%s%s/">%s</a>' % (sib, p["slug"], both(p["en"]["link"], p["ar"]["link"]))
                        for p in PAGES if p is not page)
    text = (
        '<div class="text">\n'
        '   <span class="kicker">%s</span>\n'
        '   <h2>%s</h2>\n'
        '   <p style="margin-top:20px">%s</p>\n'
        '   <p>%s</p>\n'
        '   <div class="vision"><strong>%s</strong>%s</div>\n'
        '   <p style="margin-top:22px">%s %s · <a href="../">%s</a></p>\n'
        '  </div>\n  <div class="ways">'
    ) % (both("About this program", "عن البرنامج"), both(en["h2"], ar["h2"]), both(en["p1"], ar["p1"]),
         both(en["p2"], ar["p2"]), both(en["note_h"], ar["note_h"]), both(en["note"], ar["note"]),
         both("Other programs:", "برامج أخرى:"), others, both("All courses", "كل الدورات"))
    sec = re.sub(r'<div class="text">.*?</div>\s*<div class="ways">', lambda _: text, about, count=1, flags=re.S)
    return sec.replace('id="about"', 'id="program"', 1)


def build_program(src, page, lang):
    slug, tab = page["slug"], page["tab"]
    url = page_url(lang, slug)
    alt = {"en": page_url("en", slug), "ar": page_url("ar", slug)}
    root = "../" if lang == "en" else "../../"
    m = dict(META[lang])
    c = page[lang]
    m.update(url=url, title=c["title"], description=c["description"],
             og_title=c["title"], og_description=c["description"], wa_text=c["wa_text"])

    course = dict(programs(src, lang, page_url=url, with_ids=True))[tab]
    home = META[lang]["url"]
    graph = [org_node(META[lang]),
             {"@type": "WebPage", "@id": url, "url": url, "name": c["title"], "description": c["description"],
              "inLanguage": lang, "isPartOf": {"@type": "WebSite", "@id": BASE + "#site", "url": BASE,
                                               "name": META["en"]["name"]},
              "about": {"@id": BASE + "#org"},
              "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": META[lang]["name"], "item": home},
                  {"@type": "ListItem", "position": 2, "name": c["link"], "item": url}]}},
             course]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

    out = re.sub(r"<!-- SEO:HEAD -->.*?<!-- /SEO:HEAD -->",
                 lambda _: head(src, lang, root, m=m, alt=alt, ld=ld), src, flags=re.S)
    metas = {l: {"title": page[l]["title"], "wa_text": page[l]["wa_text"]} for l in ("en", "ar")}
    out = re.sub(r"/\*SEO:JS\*/[^\n]*", lambda _: js_consts(metas), out)
    wa_href = 'data-wa href="https://wa.me/%s?text=%s"' % (WA, html.escape(
        __import__("urllib.parse").parse.quote(c["wa_text"]), quote=True))
    out = re.sub(r'data-wa href="[^"]*"', lambda _: wa_href, out)
    if lang == "ar":
        out = re.sub(r'<html[^>]*>', '<html lang="ar" dir="rtl" data-page-lang="ar">', out, count=1)
    else:
        out = re.sub(r'<html[^>]*>', '<html lang="en" dir="ltr">', out, count=1)
    out = out.replace('href="privacy.html"', 'href="%sprivacy.html"' % root)

    # Hero text
    out = re.sub(r'<span class="kicker"><span class="en">[^<]*</span><span class="ar">[^<]*</span></span>',
                 lambda _: '<span class="kicker">%s</span>' % both(page["en"]["kicker"], page["ar"]["kicker"]),
                 out, count=1)
    out = re.sub(r"<h1>.*?</h1>", lambda _: "<h1>%s</h1>" % both(page["en"]["h1"], page["ar"]["h1"]), out, count=1, flags=re.S)
    out = re.sub(r'<p class="lead">.*?</p>',
                 lambda _: '<p class="lead">%s</p>' % both(page["en"]["lead"], page["ar"]["lead"]), out, count=1, flags=re.S)

    # About + courses become one program section
    out = re.sub(r"<!-- ABOUT -->.*?<!-- HOW IT WORKS -->",
                 lambda _: "<!-- PROGRAM -->\n%s\n\n<!-- HOW IT WORKS -->" % program_section(src, page, "../"),
                 out, count=1, flags=re.S)

    # Header links that pointed to removed sections go to the home page
    for anchor in ("about", "courses"):
        out = out.replace('href="#%s"' % anchor, 'href="../#%s"' % anchor)
    out = out.replace('<a class="brand" href="#top"', '<a class="brand" href="../"')

    # Open this program's price tab and pick it in the form
    out = re.sub(r'(aria-controls="p-\w+" )aria-selected="(?:true|false)" data-prog="(\w+)"',
                 lambda mt: '%saria-selected="%s" data-prog="%s"' % (
                     mt.group(1), "true" if mt.group(2) == tab else "false", mt.group(2)), out)

    def panel(mt):
        pid = mt.group(1)
        return '<div class="ppanel" role="tabpanel" id="p-%s" aria-labelledby="tab-%s"%s>' % (
            pid, pid, "" if pid == tab else " hidden")
    out = re.sub(r'<div class="ppanel" role="tabpanel" id="p-(\w+)" aria-labelledby="tab-\w+"(?: hidden)?>', panel, out)
    out = out.replace("let prog = 'light';", "let prog = '%s';" % tab)
    out = out.replace('<option value="%s" ' % page["course"], '<option value="%s" selected ' % page["course"], 1)

    other_rel = ("../ar/%s/" % slug) if lang == "en" else ("../../%s/" % slug)
    return set_links(out, "../", other_rel, lang)


def main():
    path = os.path.join(ROOT, "index.html")
    src = open(path, encoding="utf-8").read()
    if not programs(src, "en") or not faq(src, "en"):
        raise SystemExit("Could not read programs or FAQ from index.html")
    if not LINKS_RE.search(src):
        raise SystemExit("index.html needs <!--LINKS--><!--/LINKS--> in the footer")
    open(path, "w", encoding="utf-8").write(set_links(build(src, "en"), "", "ar/", "en"))
    os.makedirs(os.path.join(ROOT, "ar"), exist_ok=True)
    open(os.path.join(ROOT, "ar", "index.html"), "w", encoding="utf-8").write(
        set_links(build(src, "ar"), "", "../", "ar"))
    for page in PAGES:
        for lang in ("en", "ar"):
            d = os.path.join(ROOT, *(["ar"] if lang == "ar" else []), page["slug"])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(build_program(src, page, lang))

    today = date.today().isoformat()
    urls = []
    for lang in ("en", "ar"):
        alts = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, META[l]["url"])
                       for l in ("en", "ar"))
        alts += '\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % META["en"]["url"]
        urls.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>%s\n  </url>" % (META[lang]["url"], today, alts))
    for page in PAGES:
        for lang in ("en", "ar"):
            alts = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, page_url(l, page["slug"]))
                           for l in ("en", "ar"))
            alts += '\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % page_url("en", page["slug"])
            urls.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>%s\n  </url>" % (
                page_url(lang, page["slug"]), today, alts))
    urls.append("  <url>\n    <loc>%sprivacy.html</loc>\n    <lastmod>%s</lastmod>\n  </url>" % (BASE, today))
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
    all_urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
    open(os.path.join(ROOT, "sitemap.txt"), "w", encoding="utf-8").write("\n".join(all_urls) + "\n")
    open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w", encoding="utf-8").write(INDEXNOW_KEY)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\nSitemap: %ssitemap.txt\n" % (BASE, BASE))
    print("built index.html, ar/index.html, %d program pages, sitemap.xml, robots.txt" % (2 * len(PAGES)))


if __name__ == "__main__":
    main()
