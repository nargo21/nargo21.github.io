# NARGO MIND

Website for NARGO MIND, an online academy for mental performance in esports.
Live at **https://nargomind.github.io/** (English), with Arabic at `/ar/` and French at `/fr/`.

## Structure

- `index.html`, `programs.html`, `method.html`, `science.html`, `academy.html`, `faq.html`, `contact.html`: English pages
- `ar/`: Arabic pages (right-to-left)
- `fr/`: French pages
- `assets/`: styles, scripts and logo
- `tools/`: the source the pages are generated from

## Editing text

All wording lives in `tools/content_en.py`, `tools/content_ar.py` and `tools/content_fr.py`.
After changing them, rebuild every page with:

```
python3 tools/build.py
```

The build checks that all three languages have the same sections before writing the pages.
