# Al Kalim Altayyeb Academy website

Live: https://mrsohib.github.io/alkalim-academy/ (Arabic: /ar/)

`index.html` is the page to edit. After any change to it, run:

    python3 tools/build_seo.py

This rebuilds the SEO head (title, description, hreflang, social tags, schema),
the Arabic copy at `ar/index.html`, `sitemap.xml` and `robots.txt`.
Do not edit `ar/index.html` by hand. If the site moves to its own domain,
change `BASE` in `tools/build_seo.py` and run the script again.
