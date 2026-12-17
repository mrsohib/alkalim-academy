# Al Kalim Altayyeb Academy website

Live: https://mrsohib.github.io/alkalim-academy/ (Arabic: /ar/)

`index.html` is the page to edit. After any change to it, run:

    python3 tools/build_seo.py

This rebuilds the SEO head (title, description, hreflang, social tags, schema),
the Arabic copy at `ar/index.html`, the program pages (kids, Tajweed, Hifz,
Arabic, in English and Arabic), `sitemap.xml` and `robots.txt`.
The program pages reuse the home page design; their text is in
`tools/program_pages.py`. Do not edit the generated `index.html` files in the
program folders or in `ar/` by hand.
Do not edit `ar/index.html` by hand. If the site moves to its own domain,
change `BASE` in `tools/build_seo.py` and run the script again.
