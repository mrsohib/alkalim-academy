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
EMAIL = "alkalimaltayyeb@gmail.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

META = {
    "en": {
        "url": BASE,
        "title": "Online Quran Classes for Kids & Adults | Al Kalim Altayyeb Academy",
        "description": "Live one-to-one online Quran, Tajweed, Arabic and Islamic Studies "
                       "classes for kids and adults who don't speak Arabic, explained in English "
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
                       "والدراسات الإسلامية لغير الناطقين بالعربية، للأطفال والكبار، بمواعيد "
                       "تناسب توقيت بلدك. احجز حصة تجريبية مجانية عبر واتساب.",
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


def programs(src, lang):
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
                           "url": META[lang]["url"] + "#pricing"})
        title = span(tabs.get(pid, ""), lang)
        if sub:
            title += " (" + span(sub.group(1), lang) + ")"
        out.append({"@type": "Course", "name": title,
                    "description": span(tip.group(1), lang) if tip else title,
                    "inLanguage": ["en", "ar"],
                    "provider": {"@id": BASE + "#org"},
                    "offers": offers,
                    "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online"}})
    return out


def jsonld(src, lang):
    m = META[lang]
    org = {"@type": "EducationalOrganization", "@id": BASE + "#org",
           "name": META["en"]["name"], "alternateName": META["ar"]["name"],
           "url": BASE, "logo": BASE + "favicon.svg", "image": BASE + "og.png",
           "email": EMAIL, "telephone": "+" + WA,
           "description": m["description"],
           "areaServed": "Worldwide",
           "knowsLanguage": ["en", "ar"],
           "contactPoint": {"@type": "ContactPoint", "contactType": "admissions",
                            "telephone": "+" + WA, "email": EMAIL,
                            "url": "https://wa.me/" + WA,
                            "availableLanguage": ["English", "Arabic"]}}
    page = {"@type": "WebPage", "@id": m["url"], "url": m["url"], "name": m["title"],
            "inLanguage": lang, "isPartOf": {"@type": "WebSite", "@id": BASE + "#site", "url": BASE,
                                             "name": META["en"]["name"]},
            "about": {"@id": BASE + "#org"}}
    graph = [org, page] + programs(src, lang)
    q = faq(src, lang)
    if q:
        graph.append({"@type": "FAQPage", "@id": m["url"] + "#faq", "mainEntity": q})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def head(src, lang, prefix):
    m = META[lang]
    e = lambda v: html.escape(v, quote=True)
    lines = [
        "<!-- SEO:HEAD -->",
        "<title>%s</title>" % e(m["title"]),
        '<meta name="description" content="%s">' % e(m["description"]),
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        '<meta name="google-site-verification" content="Y7rbpSiADnckawcOcLGCCWLr0tKd6bc39OGUkcadUI4">',
        '<link rel="canonical" href="%s">' % m["url"],
        '<link rel="alternate" hreflang="en" href="%s">' % META["en"]["url"],
        '<link rel="alternate" hreflang="ar" href="%s">' % META["ar"]["url"],
        '<link rel="alternate" hreflang="x-default" href="%s">' % META["en"]["url"],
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
        '<script type="application/ld+json">\n%s\n</script>' % jsonld(src, lang).replace("</", "<\\/"),
        "<!-- /SEO:HEAD -->",
    ]
    return "\n".join(lines)


def js_consts():
    titles = {k: v["title"] for k, v in META.items()}
    wa = {k: v["wa_text"] for k, v in META.items()}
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


def main():
    path = os.path.join(ROOT, "index.html")
    src = open(path, encoding="utf-8").read()
    if not programs(src, "en") or not faq(src, "en"):
        raise SystemExit("Could not read programs or FAQ from index.html")
    open(path, "w", encoding="utf-8").write(build(src, "en"))
    os.makedirs(os.path.join(ROOT, "ar"), exist_ok=True)
    open(os.path.join(ROOT, "ar", "index.html"), "w", encoding="utf-8").write(build(src, "ar"))

    today = date.today().isoformat()
    urls = []
    for lang in ("en", "ar"):
        alts = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, META[l]["url"])
                       for l in ("en", "ar"))
        alts += '\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % META["en"]["url"]
        urls.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>%s\n  </url>" % (META[lang]["url"], today, alts))
    urls.append("  <url>\n    <loc>%sprivacy.html</loc>\n    <lastmod>%s</lastmod>\n  </url>" % (BASE, today))
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
    print("built index.html, ar/index.html, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
