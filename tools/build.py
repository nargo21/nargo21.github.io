"""Builds the NARGO MIND static site: EN at root, AR (RTL) in /ar, FR in /fr."""
import hashlib, html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from art import icon, MARK, AUD_ART, PAGE_ART
from content_en import C as EN
from content_ar import C as AR
from content_fr import C as FR

OUT = os.path.join(os.path.dirname(__file__), '..')
LANGS = {'en': EN, 'ar': AR, 'fr': FR}
LANG_NAMES = {'en': ('English', 'EN'), 'ar': ('العربية', 'AR'), 'fr': ('Français', 'FR')}
LOCALE = {'en': 'en_US', 'ar': 'ar_AR', 'fr': 'fr_FR'}
PAGES = ['index', 'programs', 'method', 'science', 'academy', 'faq', 'contact']
NAV = ['index', 'programs', 'method', 'science', 'academy', 'faq', 'contact']

WA, WA_TXT = 'https://wa.me/962775581470', '+962 77 558 1470'
MAIL = 'nargomind@gmail.com'
IG, IG_TXT = 'https://www.instagram.com/nargo.mind/', '@nargo.mind'
TT, TT_TXT = 'https://www.tiktok.com/@nargo.mind', '@nargo.mind'
LI = 'https://www.linkedin.com/in/hassan-aljuneidi-44489835b/'
SITE = 'https://nargo21.github.io/'


def abs_url(lang, page):
    return SITE + ('' if lang == 'en' else lang + '/') + ('' if page == 'index' else page + '.html')

REFS = [
    ('Andoh, E. (2026). How psychologists are shaping the high-pressure world of esports. Monitor on Psychology, 57(3). Source for the findings of Smith et al. (2019), Wu et al. (2021), Birch et al. (2024), Poulus, Sharpe et al. (2025) and Young et al. (2026).', 'https://www.apa.org/monitor/2026/04-05/psychologists-shaping-esports'),
    ('Brown, D. J., & Fletcher, D. (2017). Effects of psychological and psychosocial interventions on sport performance: A meta-analysis. Sports Medicine.', 'https://doi.org/10.1007/s40279-016-0552-7'),
    ('Goulart, J. B., Aitken, L. S., Siddiqui, S., Cuevas, M., Cardenas, J., Beathard, K. M., & Riechman, S. E. (2023). Nutrition, lifestyle, and cognitive performance in esport athletes. Frontiers in Nutrition, 10, 1120303.', 'https://doi.org/10.3389/fnut.2023.1120303'),
    ('Lane, A. M., Totterdell, P., MacDonald, I., Devonport, T. J., Friesen, A. P., Beedie, C. J., Stanley, D., & Nevill, A. (2016). Brief online training enhances competitive performance: Findings of the BBC Lab UK psychological skills intervention study. Frontiers in Psychology, 7, 413.', 'https://doi.org/10.3389/fpsyg.2016.00413'),
    ('Lee, S., Bonnar, D., Roane, B., Gradisar, M., Dunican, I. C., Lastella, M., Maisey, G., & Suh, S. (2021). Sleep characteristics and mood of professional esports athletes: A multi-national study. International Journal of Environmental Research and Public Health, 18(2), 664.', 'https://doi.org/10.3390/ijerph18020664'),
    ('Leis, O., Sharpe, B. T., Pelikan, V., Fritsch, J., Nicholls, A. R., & Poulus, D. (2024). Stressors and coping strategies in esports: A systematic review. International Review of Sport and Exercise Psychology.', 'https://doi.org/10.1080/1750984X.2024.2386528'),
    ('Lochbaum, M., et al. (2022). Sport psychology and performance meta-analyses: A systematic review of the literature. PLOS ONE.', 'https://doi.org/10.1371/journal.pone.0263408'),
    ('Manikandan, K., Madduri, K. S., Irby, J., & Coza, A. (2025). Predicting the onset of acute performance decline in esports. Computers in Human Behavior, 168, 108648.', 'https://doi.org/10.1016/j.chb.2025.108648'),
    ('Monma, T., Matsui, T., Koyama, S., et al. (2026). Prevalence and factors associated with poor subjective sleep quality among electronic sports players: A cross-sectional study. SAGE Open.', 'https://doi.org/10.1177/21582440261420180'),
    ('Pedraza-Ramirez, I., Sharpe, B. T., Behnke, M., Toth, A. J., & Poulus, D. R. (2025). The psychology of esports: Trends, challenges, and future directions. Psychology of Sport and Exercise, 81, 102967.', 'https://eprints.chi.ac.uk/id/eprint/8192/'),
    ('Poulus, D. R., Coulter, T. J., Trotter, M. G., & Polman, R. (2022). Longitudinal analysis of stressors, stress, coping and coping effectiveness in elite esports athletes. Psychology of Sport and Exercise, 60, 102093.', 'https://researchportal.scu.edu.au/esploro/outputs/journalArticle/Longitudinal-analysis-of-stressors-stress-coping/991012976768702368'),
    ('Reinebo, G., Alfonsson, S., Jansson-Fröjmark, M., Rozental, A., & Lundgren, T. (2024). Effects of psychological interventions to enhance athletic performance: A systematic review and meta-analysis. Sports Medicine, 54, 347–373.', 'https://doi.org/10.1007/s40279-023-01931-z'),
    ('Sanz-Milone, V., Yoshinori, P., & Maculano Esteves, A. (2021). Sleep quality of professional e-Sports athletes (Counter Strike: Global Offensive). International Journal of Esports, 2(2).', 'https://www.ijesports.org/article/45/html'),
    ('Sharpe, B. T., & Birch, P. D. J. Psychology of Esports special issue: A catalyst for change.', 'https://eprints.chi.ac.uk/7898/'),
    ('Sharpe, B. T., Leis, O., Moore, L., Sharpe, A. T. R., Seymour, S., Obine, E. A. C., & Poulus, D. (2024). Reappraisal and mindset interventions on pressurised esport performance. Applied Psychology, 73(4), 2178–2199.', 'https://doi.org/10.1111/apps.12544'),
    ('Tholl, C., Soffner, M., & Froböse, I. (2024). How strenuous is esports? Perceived physical exertion and physical state during competitive video gaming. Frontiers in Sports and Active Living, 6, 1370485.', 'https://doi.org/10.3389/fspor.2024.1370485'),
    ('Trotter, M. G., Obine, E. A. C., & Sharpe, B. T. (2023). Self-regulation, stress appraisal, and esport action performance. Frontiers in Psychology, 14, 1265778.', 'https://doi.org/10.3389/fpsyg.2023.1265778'),
    ('Wang, W., Schweickle, M. J., Arnold, E. R., & Vella, S. A. (2025). Psychological interventions to improve elite athlete mental wellbeing: A systematic review and meta-analysis. Sports Medicine, 55, 877–897.', 'https://doi.org/10.1007/s40279-024-02173-3'),
]

# Reinebo et al. 2024: Hedges' g and 95% CI vs control
FOREST = [(0.83, 0.21, 1.45), (0.67, 0.01, 1.32), (0.75, 0.14, 1.36)]
AX_MIN, AX_MAX = -0.5, 1.6


def e(s):
    return html.escape(s, quote=False)


def a(s):
    return html.escape(s, quote=True)


def pre(lang):
    return '' if lang == 'en' else '../'


def href(from_lang, to_lang, page, frag=''):
    d = pre(from_lang) + ('' if to_lang == 'en' else to_lang + '/')
    # Home pages link to their folder ("./", "../ar/"), never ".../index.html", so each has one clean URL.
    p = (d or './') if page == 'index' else d + page + '.html'
    return p + (('#' + frag) if frag else '')


SLOGAN = ('Train the Mind.', 'Elevate the Game.')


def ver(rel):
    with open(os.path.join(OUT, rel), 'rb') as fh:
        return hashlib.sha1(fh.read()).hexdigest()[:8]


def slogan(cls):
    return f'<span class="slogan {cls}" dir="ltr" lang="en"><span>{e(SLOGAN[0])}</span> <em>{e(SLOGAN[1])}</em></span>'


def ext(url, inner, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{a(url)}" target="_blank" rel="noopener">{inner}</a>'


def schema(lang, page):
    """JSON-LD for Google: the organisation, the site, this page, and the service on home/programs.
    Every URL comes from SITE, so moving to a custom domain updates it all."""
    C = LANGS[lang]
    title, desc = C['meta'][page]
    org = {'@id': SITE + '#org'}
    graph = [
        {'@type': 'Organization', '@id': SITE + '#org', 'name': 'NARGO MIND', 'url': SITE,
         'logo': {'@type': 'ImageObject', 'url': SITE + 'assets/img/logo-512.png', 'width': 512, 'height': 512},
         'image': SITE + 'assets/img/og.jpg', 'slogan': ' '.join(SLOGAN),
         'description': C['meta']['index'][1], 'sameAs': [IG, TT, LI],
         'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer service', 'url': WA,
                          'availableLanguage': ['English', 'Arabic', 'French']}},
        {'@type': 'WebSite', '@id': SITE + '#website', 'url': SITE, 'name': 'NARGO MIND',
         'publisher': org, 'inLanguage': list(LANGS)},
        {'@type': 'WebPage', '@id': abs_url(lang, page) + '#webpage', 'url': abs_url(lang, page),
         'name': title, 'description': desc, 'inLanguage': lang,
         'isPartOf': {'@id': SITE + '#website'}, 'about': org},
    ]
    if page in ('index', 'programs'):
        graph.append({'@type': 'Service', '@id': abs_url(lang, 'programs') + '#service',
                      'name': C['home']['label'], 'serviceType': 'Esports mental performance coaching',
                      'description': C['meta']['programs'][1], 'provider': org,
                      'url': abs_url(lang, 'programs'), 'availableChannel': {'@type': 'ServiceChannel', 'serviceUrl': WA},
                      'areaServed': 'Worldwide', 'inLanguage': lang})
    if page != 'index':
        nav = C['nav']
        graph.append({'@type': 'BreadcrumbList', '@id': abs_url(lang, page) + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': nav['index'], 'item': abs_url(lang, 'index')},
            {'@type': 'ListItem', 'position': 2, 'name': nav[page], 'item': abs_url(lang, page)}]})
        graph[2]['breadcrumb'] = {'@id': abs_url(lang, page) + '#breadcrumb'}
    if page == 'faq':
        graph[2]['@type'] = ['WebPage', 'FAQPage']
        graph[2]['mainEntity'] = [{'@type': 'Question', 'name': q,
                                   'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in C['faq']['items']]
    data = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))
    return '<script type="application/ld+json">' + data.replace('</', '<\\/') + '</script>'


# ---------------- shared chrome ----------------

def head(lang, page):
    C = LANGS[lang]
    title, desc = C['meta'][page]
    p = pre(lang)
    # Fonts are self-hosted (@font-face in site.css); preload the ones this page shows first.
    first = ('readex-pro-arabic', 'readex-pro-latin') if lang == 'ar' else ('inter-latin', 'space-grotesk-latin')
    fonts = ''.join(f'<link rel="preload" href="{p}assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in first)
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{abs_url(l, page)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{abs_url("en", page)}"><link rel="canonical" href="{abs_url(lang, page)}"><meta property="og:url" content="{abs_url(lang, page)}">'
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{a(desc)}">
<meta name="theme-color" content="#070B14">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NARGO MIND">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="NARGO MIND: Train the Mind. Elevate the Game.">
<meta name="twitter:card" content="summary_large_image">
{alts}
{schema(lang, page)}
<link rel="icon" href="{p}favicon.ico" sizes="48x48">
<link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
{fonts}
<link rel="stylesheet" href="{p}assets/css/site.css?v={ver('assets/css/site.css')}">
</head>
<body>
'''


def header(lang, page):
    C = LANGS[lang]
    ui, nav = C['ui'], C['nav']
    links = ''.join(
        f'<a href="{href(lang, lang, p)}"{" aria-current=page" if p == page else ""}>{e(nav[p])}</a>' for p in NAV)
    langs = ''.join(
        f'<li><a href="{href(lang, l, page)}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""}>'
        f'{e(LANG_NAMES[l][0])}<small>{LANG_NAMES[l][1]}</small></a></li>' for l in LANGS)
    dlinks = ''.join(
        f'<a href="{href(lang, lang, p)}"{" aria-current=page" if p == page else ""}>{e(nav[p])}{icon("arrow", "flip")}</a>' for p in NAV)
    return f'''<a class="skip" href="#main">{e(ui['skip'])}</a>
<header class="hdr"><div class="wrap">
<a class="brand" href="{href(lang, lang, 'index')}" aria-label="NARGO MIND — {a(nav['index'])}">{MARK}<b dir="ltr">NARGO <span>MIND</span></b></a>
<nav class="nav" aria-label="{a(ui['nav_main'])}">{links}</nav>
<div class="hdr-end">
<div class="lang"><button type="button" aria-expanded="false" aria-controls="lang-menu" aria-label="{a(ui['lang'])}: {LANG_NAMES[lang][1]}">{icon('globe')}<span>{LANG_NAMES[lang][1]}</span></button><ul id="lang-menu">{langs}</ul></div>
<a class="btn btn-p hdr-cta" href="{href(lang, lang, 'contact')}">{e(ui['talk'])}</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer"><i aria-hidden="true"><b></b><b></b><b></b></i><span class="t">{e(ui['menu'])}</span></button>
</div></div></header>
<div class="drawer" id="drawer" inert>
<button class="drawer-close" type="button" aria-label="{a(ui['close'])}">{icon('close')}</button>
<nav aria-label="{a(ui['nav_mobile'])}">{dlinks}</nav>
<div class="row">{ext(WA, icon('chat') + e(ui['wa']), 'btn btn-p')}</div>
</div>
'''


def footer(lang):
    C = LANGS[lang]
    f, nav, tabs = C['footer'], C['nav'], C['programs']['tabs']
    acad = ''.join(f'<li><a href="{href(lang, lang, p)}">{e(nav[p])}</a></li>' for p in ['academy', 'method', 'science', 'faq'])
    prog = ''.join(f'<li><a href="{href(lang, lang, "programs", k)}">{e(v)}</a></li>' for k, v in tabs)
    ch = C['contact']['ch']
    conn = (f'<li>{ext(WA, e(ch["wa"]))}</li><li><a href="mailto:{MAIL}">{e(ch["mail"])}</a></li>'
            f'<li>{ext(IG, e(ch["ig"]))}</li><li>{ext(TT, e(ch["tt"]))}</li><li>{ext(LI, e(ch["li"]))}</li>')
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-top">
<div><a class="brand" href="{href(lang, lang, 'index')}">{MARK}<b dir="ltr">NARGO <span>MIND</span></b></a><p>{e(f['blurb'])}</p>{slogan('ftr-slogan')}</div>
<div><h2>{e(f['h_acad'])}</h2><ul>{acad}</ul></div>
<div><h2>{e(f['h_prog'])}</h2><ul>{prog}</ul></div>
<div><h2>{e(f['h_conn'])}</h2><ul>{conn}</ul></div>
</div>
<div class="ftr-bot"><span>© <span data-year>2026</span> NARGO MIND. {e(f['rights'])}</span></div>
</div></footer>
<script src="{pre(lang)}assets/js/site.js?v={ver('assets/js/site.js')}"></script>
</body>
</html>
'''


def note(lang):
    h, p = LANGS[lang]['note']
    return f'<section class="band tight"><div class="wrap"><div class="note rv"><h3>{e(h)}</h3><p>{e(p)}</p></div></div></section>'


def cta(lang, h=None, p=None):
    C = LANGS[lang]
    h = h or C['home']['cta_h']
    p = p or C['home']['cta_p']
    return f'''<section class="band"><div class="wrap"><div class="cta rv">
<svg class="bg" viewBox="0 0 64 64" fill="none" aria-hidden="true"><circle cx="32" cy="32" r="28" stroke="#2BD4E3" stroke-width="1"/><circle cx="32" cy="32" r="18" stroke="#2BD4E3" stroke-width="1"/><path d="M32 0v64M0 32h64" stroke="#2BD4E3" stroke-width=".6"/></svg>
<div><h2 class="h2">{e(h)}</h2><p>{e(p)}</p></div>
<div class="row">{ext(WA, icon('chat') + e(C['ui']['wa']), 'btn btn-p')}<a class="btn btn-g" href="{href(lang, lang, 'contact')}">{e(C['ui']['all_contact'])}</a></div>
</div></div></section>'''


def phero(lang, page, label, h1, lead):
    return f'''<section class="phero"><div class="wrap">
<div><span class="label">{e(label)}</span><h1>{e(h1)}</h1><p class="lead">{e(lead)}</p></div>
<div class="art">{PAGE_ART[page]}</div>
</div></section>'''


def sec_head(label, h2, lead=None):
    l = f'<p class="lead">{e(lead)}</p>' if lead else ''
    return f'<div class="sec-head rv"><span class="label">{e(label)}</span><h2 class="h2">{e(h2)}</h2>{l}</div>'


# ---------------- pages ----------------

def page_index(lang):
    C, H = LANGS[lang], LANGS[lang]['home']
    ui = C['ui']
    hud = ''.join(f'<div><i></i><span><b>{e(k)}</b> · {e(v)}</span></div>' for k, v in H['hud'])
    fs, fm, fe = H['field']
    mq = ''.join(f'<span>{e(w)}</span>' for w in H['marquee'])
    sep = ',' if lang == 'fr' else '.'
    # Three cards; each one rotates through every third fact (card 0: facts 0, 3, 6, 9 ...).
    stats = ''
    for c in range(3):
        idx = list(range(c, len(H['stats']), 3))
        slides = ''
        for j, i in enumerate(idx):
            n, p_, suf, txt = H['stats'][i][:4]
            src = EN['home']['stats'][i][4]
            shown = n.replace('.', sep)
            slides += (f'<div class="slide{" on" if j == 0 else ""}"{"" if j == 0 else " aria-hidden=true"}>'
                       f'<b data-count="{n}" data-suf="{a(suf)}" data-sep="{sep}">{e(shown + suf)}</b>'
                       f'<p>{e(txt)}</p><cite dir="ltr">{e(src)}</cite></div>')
        k = len(idx)
        dots = ''.join(f'<button type="button" class="dot{" on" if j == 0 else ""}" aria-label="{a(H["fact_go"].format(j + 1, k))}"{" aria-current=true" if j == 0 else ""}></button>' for j in range(k))
        stats += (f'<div class="stat rv d{c}" data-rot="{c}" role="group" aria-roledescription="carousel" aria-label="{a(H["gap_label"])} {c + 1}">'
                  f'<div class="slides">{slides}</div>'
                  f'<div class="ctrl"><button type="button" class="nav-b prev" aria-label="{a(H["fact_prev"])}">{icon("arrow", "flip back")}</button>'
                  f'<div class="dots">{dots}</div><span class="cnt" aria-hidden="true"><b>1</b>/{k}</span>'
                  f'<button type="button" class="nav-b next" aria-label="{a(H["fact_next"])}">{icon("arrow", "flip")}</button></div>'
                  f'<span class="bar" aria-hidden="true"></span></div>')
    hint = f'<p class="stats-hint">{icon("swipe")}<span>{e(H["fact_hint"])}</span></p>'
    feed = ''.join(f'<span>{e(x)}</span>' for x in H['feed'])
    feed = (f'<div class="feed" role="region" aria-label="{a(H["feed_label"])}"><span class="feed-tag"><i></i>{e(H["feed_label"])}</span>'
            f'<div class="feed-track"><div><p>{feed}</p><p aria-hidden="true">{feed}</p></div></div>'
            f'<button class="feed-btn" type="button" aria-pressed="false" aria-label="{a(H["feed_pause"])}" data-pause="{a(H["feed_pause"])}" data-play="{a(H["feed_play"])}">'
            '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path class="ic-pause" d="M4 3h3v10H4zM9 3h3v10H9z"/><path class="ic-play" d="M5 3l8 5-8 5z"/></svg></button></div>')
    pills = ''.join(f'<div class="card rv d{i % 3}"><div class="ico">{icon(ic)}</div><h3 class="h3">{e(t)}</h3><p>{e(d)}</p></div>'
                    for i, (ic, t, d) in enumerate(H['pillars']))
    aud = ''.join(f'<a class="rv d{i}" href="{href(lang, lang, "programs", k)}"><div class="pic">{AUD_ART[k]}</div>'
                  f'<div class="txt"><h3 class="h3">{e(t)}</h3><p>{e(d)}</p><span class="more">{e(ui["explore"])}{icon("arrow", "flip")}</span></div></a>'
                  for i, (k, t, d) in enumerate(H['aud']))
    steps = ''.join(f'<div class="step rv d{i}"><div class="dot">{icon(ic)}</div><h3 class="h3">{e(t)}</h3><p>{e(d)}</p></div>'
                    for i, (ic, t, d) in enumerate(H['how']))
    finds = ''
    for i, fd in enumerate(H['finds']):
        txt = fd[0] if isinstance(fd, tuple) else fd
        finds += f'<div class="find rv d{i}"><p>{e(txt)}</p><cite dir="ltr">{e(EN["home"]["finds"][i][1])}</cite></div>'
    return f'''{head(lang, 'index')}{header(lang, 'index')}
<main id="main">
<section class="hero">
<div class="stage">
<div class="wrap hero-top">
<div class="hero-title"><span class="label">{e(H['label'])}</span><h1 class="h1 hero-slogan" dir="ltr" lang="en" style="margin-top:18px"><span>{e(SLOGAN[0])}</span> <em>{e(SLOGAN[1])}</em></h1></div>
<div><p class="lead">{e(H['lead'])}</p>
<div class="row"><a class="btn btn-p" href="{href(lang, lang, 'programs')}">{e(ui['explore'])}{icon('arrow', 'flip')}</a><a class="btn btn-g" href="{href(lang, lang, 'contact')}">{e(ui['talk'])}</a></div></div>
<div class="hud">{hud}</div>
</div>
<div class="field" role="img" aria-label="{a(fs)} → {a(fm)} → {a(fe)}"><canvas></canvas>
<span class="field-tag s" aria-hidden="true">{e(fs)}</span><span class="field-tag m" aria-hidden="true">{e(fm)}</span><span class="field-tag e" aria-hidden="true">{e(fe)}</span></div>
</div>
<div class="marquee" aria-hidden="true"><div>{mq}{mq}</div></div>
</section>
<section class="band"><div class="wrap">{sec_head(H['gap_label'], H['gap_h2'], H['gap_lead'])}{hint}<div class="stats">{stats}</div>{feed}</div></section>
<section class="band alt"><div class="wrap">{sec_head(H['pill_label'], H['pill_h2'])}<div class="grid3">{pills}</div></div></section>
<section class="band"><div class="wrap">{sec_head(H['aud_label'], H['aud_h2'])}<div class="aud">{aud}</div></div></section>
<section class="band alt"><div class="wrap">{sec_head(H['how_label'], H['how_h2'])}<div class="steps">{steps}</div>
<div class="row" style="margin-top:44px"><a class="btn btn-g" href="{href(lang, lang, 'method')}">{e(H['how_more'])}{icon('arrow', 'flip')}</a></div></div></section>
<section class="band"><div class="wrap split">
<div>{sec_head(H['sci_label'], H['sci_h2'], H['sci_lead'])}<a class="btn btn-g rv" href="{href(lang, lang, 'science')}">{e(H['sci_more'])}{icon('arrow', 'flip')}</a></div>
<div class="finds">{finds}</div>
</div></section>
{cta(lang)}
</main>
{footer(lang)}'''


def pcard(P, it):
    li = ''.join(f'<li>{icon("check")}<span>{e(x)}</span></li>' for x in it['li'])
    feat = ' feature' if it.get('feature') else ''
    return (f'<article class="pcard{feat}"><span class="tag">{e(it["tag"])}</span><h3 class="h3">{e(it["name"])}</h3>'
            f'<p>{e(it["p"])}</p><ul>{li}</ul>'
            f'<div class="meta"><span><b>{e(P["fmt"][0])}:</b> {e(P["fmt"][1])}</span><span><b>{e(P["dur"][0])}:</b> {e(P["dur"][1])}</span></div></article>')


def page_programs(lang):
    C, P = LANGS[lang], LANGS[lang]['programs']
    tabs = ''.join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{"true" if i == 0 else "false"}" data-hash="{k}">{e(v)}</button>'
                   for i, (k, v) in enumerate(P['tabs']))
    panels = ''.join(f'<div class="panel" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}" tabindex="0"><h2 class="sr">{e(v)}</h2><div class="prog">{"".join(pcard(P, it) for it in P["items"][k])}</div></div>'
                     for k, v in P['tabs'])
    return f'''{head(lang, 'programs')}{header(lang, 'programs')}
<main id="main">
{phero(lang, 'programs', P['label'], P['h1'], P['lead'])}
<section class="band"><div class="wrap">
<div class="tabs" role="tablist" aria-label="{a(P['label'])}"><span class="pill" aria-hidden="true"></span>{tabs}</div>
{panels}
</div></section>
{cta(lang, P['bottom_h'], P['bottom_p'])}
</main>
{footer(lang)}'''


def page_method(lang):
    C, M = LANGS[lang], LANGS[lang]['method']
    pr = ''.join(f'<div class="rv d{i % 3}"><h3 class="h3">{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(M['principles']))
    ph = ''.join(f'''<div class="phase rv"><div class="k"><div class="dot">{icon(ic)}</div><div><h3 class="h2" style="font-size:clamp(26px,3vw,34px)">{e(n)}</h3><p class="mute" style="margin-top:10px">{e(p)}</p></div></div>
<dl><div><dt>{e(M['do_k'])}</dt><dd>{e(do)}</dd></div><div><dt>{e(M['get_k'])}</dt><dd>{e(get)}</dd></div></dl></div>''' for ic, n, p, do, get in M['phases'])
    ses = ''.join(f'<div class="rv d{i}"><b>{e(t)}</b><p>{e(d)}</p></div>' for i, (t, d) in enumerate(M['session']))
    return f'''{head(lang, 'method')}{header(lang, 'method')}
<main id="main">
{phero(lang, 'method', M['label'], M['h1'], M['lead'])}
<section class="band"><div class="wrap">{sec_head(M['pr_label'], M['pr_h2'])}<div class="princ">{pr}</div></div></section>
<section class="band alt"><div class="wrap">{sec_head(M['ph_label'], M['ph_h2'])}{ph}</div></section>
<section class="band"><div class="wrap">{sec_head(M['ses_label'], M['ses_h2'])}<div class="tl">{ses}</div></div></section>
{cta(lang)}
</main>
{footer(lang)}'''


def forest(lang):
    S = LANGS[lang]['science']
    pos = lambda v: (v - AX_MIN) / (AX_MAX - AX_MIN) * 100
    dirv = 'rtl' if lang == 'ar' else 'ltr'
    rows = ''
    for label, (g, lo, hi) in zip(S['forest_rows'], FOREST):
        val = f'{g:.2f}'.replace('.', ',') if lang == 'fr' else f'{g:.2f}'
        rows += (f'<div class="fp-row"><span dir="{dirv}">{e(label)}</span><div class="fp-track"><i class="fp-zero" style="left:{pos(0):.1f}%"></i>'
                 f'<i class="fp-ci" style="left:{pos(lo):.1f}%;width:{pos(hi) - pos(lo):.1f}%"></i><i class="fp-pt" style="left:{pos(g):.1f}%"></i></div>'
                 f'<b class="fp-val">{val}</b></div>')
    ticks = ''.join(f'<span style="left:{pos(t):.1f}%">{(str(t).replace(".", ",") if lang == "fr" else str(t))}</span>' for t in [0, 0.5, 1.0, 1.5])
    return (f'<figure class="forest rv"><div class="fp" dir="ltr">{rows}<div class="fp-axis"><div></div><div>{ticks}</div><div></div></div>'
            f'<div class="fp-axis"><div></div><div><span style="left:{pos(0):.1f}%" dir="{dirv}">{e(S["forest_zero"])}</span></div><div></div></div></div>'
            f'<figcaption>{e(S["forest_cap"])}</figcaption></figure>')


def page_science(lang):
    S = LANGS[lang]['science']
    ENS = EN['science']
    toc = ''.join(f'<a href="#{tid}">{e(h)}</a>' for tid, h, _, _ in S['topics'])
    toc += f'<a href="#approach">{e(S["ours_label"])}</a><a href="#refs">{e(S["refs_h"])}</a>'
    topics = ''
    for ti, (tid, h, p, items) in enumerate(S['topics']):
        ev = ''
        for ii, it in enumerate(items):
            txt = it[0] if isinstance(it, tuple) else it
            _, cite, caution = ENS['topics'][ti][3][ii]
            ev += f'<div class="rv{" caution" if caution else ""}"><p>{e(txt)}</p><cite dir="ltr">{e(cite)}</cite></div>'
        extra = forest(lang) if tid == 'sport' else ''
        topics += f'<section class="topic" id="{tid}"><h2 class="rv">{e(h)}</h2><p class="rv">{e(p)}</p><div class="ev">{ev}</div>{"<div style=margin-top:24px>" + extra + "</div>" if extra else ""}</section>'
    ours = ''.join(f'<li class="rv">{icon("check")}<p>{e(x)}</p></li>' for x in S['ours'])
    refs = ''.join(f'<li dir="ltr">{e(t)} {ext(u, e(u))}</li>' for t, u in REFS)
    return f'''{head(lang, 'science')}{header(lang, 'science')}
<main id="main">
{phero(lang, 'science', S['label'], S['h1'], S['lead'])}
<section class="band"><div class="wrap sci">
<nav class="toc" aria-label="{a(S['toc'])}">{toc}</nav>
<div>{topics}
<section class="topic" id="approach"><span class="label">{e(S['ours_label'])}</span><h2 style="margin-top:14px">{e(S['ours_h'])}</h2><ol class="ours" style="margin-top:24px">{ours}</ol></section>
<section class="topic" id="refs"><h2>{e(S['refs_h'])}</h2><ol class="refs">{refs}</ol></section>
</div></div></section>
{cta(lang)}
</main>
{footer(lang)}'''


def page_academy(lang):
    A = LANGS[lang]['academy']
    story = ''.join(f'<p class="lead rv" style="max-width:none">{e(s)}</p>' for s in A['story'])
    vals = ''.join(f'<div class="card rv d{i}"><div class="ico">{icon(ic)}</div><h3 class="h3">{e(t)}</h3><p>{e(d)}</p></div>' for i, (ic, t, d) in enumerate(A['values']))
    slots = ''.join(f'<div class="rv d{i}">{icon("user")}<b>{e(A["coach_slot"])}</b><span>{e(A["coach_soon"])}</span></div>' for i in range(3))
    return f'''{head(lang, 'academy')}{header(lang, 'academy')}
<main id="main">
{phero(lang, 'academy', A['label'], A['h1'], A['lead'])}
<section class="band"><div class="wrap split">
<div>{sec_head(A['story_label'], A['story_h'])}</div>
<div style="display:grid;gap:20px">{story}</div>
</div></section>
<section class="band alt"><div class="wrap">{sec_head(A['values_label'], A['values_h2'])}<div class="values">{vals}</div></div></section>
<section class="band"><div class="wrap">{sec_head(A['coach_label'], A['coach_h2'], A['coach_p'])}<div class="coach">{slots}</div>
<div class="note rv" style="margin-top:28px;border-color:rgba(43,212,227,.35);background:rgba(43,212,227,.04)"><h3 style="color:var(--cy)">{e(A['join_h'])}</h3><div style="display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;justify-content:space-between"><p>{e(A['join_p'])}</p><a class="btn btn-g" href="mailto:{MAIL}?subject=Coach%20with%20NARGO%20MIND">{e(A['join_b'])}</a></div></div>
</div></section>
</main>
{footer(lang)}'''


def page_faq(lang):
    F = LANGS[lang]['faq']
    items = ''.join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{e(q)}<i aria-hidden="true"></i></summary><div class="a">{e(ans)}</div></details>'
                    for i, (q, ans) in enumerate(F['items']))
    return f'''{head(lang, 'faq')}{header(lang, 'faq')}
<main id="main">
{phero(lang, 'faq', F['label'], F['h1'], F['lead'])}
<section class="band"><div class="wrap"><div class="faq">{items}</div></div></section>
{cta(lang)}
</main>
{footer(lang)}'''


def page_contact(lang):
    C, K = LANGS[lang], LANGS[lang]['contact']
    ch = K['ch']
    ui = C['ui']

    def card(cls, ic, label, val, url, action, tag=''):
        t = f' <span class="tag" style="font-size:12px;color:var(--lime);border:1px solid rgba(195,241,96,.4);padding:2px 8px;border-radius:999px;margin-inline-start:8px;vertical-align:middle">{e(tag)}</span>' if tag else ''
        tgt = '' if url.startswith('mailto:') else ' target="_blank" rel="noopener"'
        return (f'<div class="ch {cls} rv"><div class="ico">{icon(ic)}</div><div><b><a href="{a(url)}"{tgt}>{e(label)}</a>{t}</b>'
                f'<span>{e(val)}</span></div>{action}</div>')
    cards = (card('main', 'chat', ch['wa'], WA_TXT, WA, icon('ext', 'flip'), K['rec'])
             + card('', 'mail', ch['mail'], MAIL, f'mailto:{MAIL}', f'<button class="copy" type="button" data-copy="{MAIL}" data-done="{a(ui["copied"])}">{e(ui["copy"])}</button>')
             + card('', 'insta', ch['ig'], IG_TXT, IG, icon('ext', 'flip'))
             + card('', 'tiktok', ch['tt'], TT_TXT, TT, icon('ext', 'flip'))
             + card('', 'linkedin', ch['li'], K['li_v'], LI, icon('ext', 'flip')))
    inc = ''.join(f'<li>{icon("check")}<span>{e(x)}</span></li>' for x in K['inc'])
    return f'''{head(lang, 'contact')}{header(lang, 'contact')}
<main id="main">
{phero(lang, 'contact', K['label'], K['h1'], K['lead'])}
<section class="band"><div class="wrap"><div class="chan">{cards}</div></div></section>
<section class="band alt"><div class="wrap split" style="align-items:start">
<div class="rv"><h2 class="h2" style="font-size:clamp(26px,3vw,36px);margin-bottom:22px">{e(K['inc_h'])}</h2><ul class="check">{inc}</ul></div>
<div class="card rv"><div class="ico">{icon('users')}</div><h3 class="h3">{e(K['org_h'])}</h3><p>{e(K['org_p'])}</p>
<div class="row" style="margin-top:8px"><a class="btn btn-p" href="mailto:{MAIL}">{icon('mail')}{e(ch['mail'])}</a><button class="btn btn-g copy" type="button" data-copy="{MAIL}" data-done="{a(ui['copied'])}">{e(K['copy_email'])}</button></div></div>
</div></section>
</main>
{footer(lang)}'''


BUILDERS = {'index': page_index, 'programs': page_programs, 'method': page_method, 'science': page_science,
            'academy': page_academy, 'faq': page_faq, 'contact': page_contact}


def check_parity():
    """Every language must have the same keys and list lengths as English."""
    def walk(en, other, path):
        if isinstance(en, dict):
            assert isinstance(other, dict), path
            assert set(en) == set(other), f'{path}: {set(en) ^ set(other)}'
            for k in en:
                walk(en[k], other[k], f'{path}.{k}')
        elif isinstance(en, list):
            assert isinstance(other, list) and len(en) == len(other), f'{path}: length {len(en)} vs {len(other) if isinstance(other, list) else "?"}'
            for i, (x, y) in enumerate(zip(en, other)):
                if isinstance(x, (dict, list)):
                    walk(x, y, f'{path}[{i}]')
    for l in ('ar', 'fr'):
        walk(EN, LANGS[l], l)
        for i, t in enumerate(EN['science']['topics']):
            o = LANGS[l]['science']['topics'][i]
            assert t[0] == o[0] and len(t[3]) == len(o[3]), f'{l} science topic {t[0]}'
        assert len(EN['home']['stats']) == len(LANGS[l]['home']['stats'])
        assert len(EN['home']['finds']) == len(LANGS[l]['home']['finds'])


def sitemap():
    """sitemap.xml with every page in every language, each listing its translations."""
    urls = ''
    for page in PAGES:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{abs_url(l, page)}"/>' for l in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("en", page)}"/>'
        for lang in LANGS:
            urls += f'<url><loc>{abs_url(lang, page)}</loc>{alts}</url>\n'
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            f'{urls}</urlset>\n')


def robots():
    return f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n'


if __name__ == '__main__':
    check_parity()
    for lang in LANGS:
        d = OUT if lang == 'en' else os.path.join(OUT, lang)
        os.makedirs(d, exist_ok=True)
        for p in PAGES:
            with open(os.path.join(d, p + '.html'), 'w', encoding='utf-8') as fh:
                fh.write(BUILDERS[p](lang))
    for name, body in (('sitemap.xml', sitemap()), ('robots.txt', robots())):
        with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
            fh.write(body)
    print('built', len(LANGS) * len(PAGES), 'pages + sitemap.xml, robots.txt')
