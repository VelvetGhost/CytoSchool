# -*- coding: utf-8 -*-
import os

BASE = "/home/claude/cytologie-atlas"

# ---------- Nav builders ----------

def root_sidebar(active):
    basis_active = ' is-active' if active == 'basis' else ''
    return f'''  <nav class="sidebar" aria-label="Onderdelen">
    <a href="index.html" class="sidebar__mark">Cytologie Atlas</a>
    <p class="sidebar__tag">Leren cellen te herkennen, orgaan voor orgaan</p>
    <div class="nav-group">
      <a class="nav-group__title{basis_active}" href="basis.html">Basis</a>
    </div>
    <div class="nav-group">
      <p class="nav-group__title">Organen</p>
      <ul class="nav-sublist">
        <li><a href="cervix/index.html">Cervix / gynaecologisch</a></li>
      </ul>
    </div>
    <p class="sidebar__note">Meer organen volgen — deze site is in opbouw.</p>
  </nav>'''

ONTSTEKINGEN = [
    ("candida", "Candida (schimmel)"),
    ("trichomonas", "Trichomonas vaginalis"),
    ("bacteriele-vaginose", "Bacteriële vaginose"),
    ("actinomyces", "Actinomyces"),
    ("herpes-simplex", "Herpes simplex effect"),
]

AFWIJKINGEN = [
    ("asc-us", "ASC-US"),
    ("lsil", "LSIL"),
    ("hsil", "HSIL"),
    ("plaveiselcelcarcinoom", "Plaveiselcelcarcinoom"),
    ("agc", "Atypische cilindercellen (AGC)"),
]

def cervix_sidebar(loc_depth, active_key):
    # loc_depth: 1 = inside cervix/, 2 = inside cervix/ontstekingen or cervix/afwijkingen
    root_pfx = "../" if loc_depth == 1 else "../../"
    cervix_pfx = "" if loc_depth == 1 else "../"

    normal_active = ' is-active' if active_key == 'normaal' else ''

    ont_items = []
    for key, title in ONTSTEKINGEN:
        a = ' is-active' if active_key == f'ont:{key}' else ''
        ont_items.append(f'        <li><a class="{a.strip()}" href="{cervix_pfx}ontstekingen/{key}.html">{title}</a></li>')
    ont_html = "\n".join(ont_items)

    afw_items = []
    for key, title in AFWIJKINGEN:
        a = ' is-active' if active_key == f'afw:{key}' else ''
        afw_items.append(f'        <li><a class="{a.strip()}" href="{cervix_pfx}afwijkingen/{key}.html">{title}</a></li>')
    afw_html = "\n".join(afw_items)

    return f'''  <nav class="sidebar" aria-label="Cervix module">
    <a href="{root_pfx}index.html" class="sidebar__back">← Alle organen</a>
    <a href="{cervix_pfx}index.html" class="sidebar__mark">Cervix / gynaecologisch</a>
    <p class="sidebar__tag">Normale cellen, ontstekingen en epitheelafwijkingen</p>
    <div class="nav-group">
      <a class="nav-group__title{normal_active}" href="{cervix_pfx}normale-cellen.html">Normale cellen</a>
    </div>
    <div class="nav-group">
      <p class="nav-group__title">Ontstekingen &amp; infecties</p>
      <ul class="nav-sublist">
{ont_html}
      </ul>
    </div>
    <div class="nav-group">
      <p class="nav-group__title">Epitheelafwijkingen</p>
      <ul class="nav-sublist">
{afw_html}
      </ul>
    </div>
  </nav>'''

def page_shell(title, style_href, sidebar_html, main_html):
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="stylesheet" href="{style_href}">
</head>
<body>
<div class="layout">
{sidebar_html}
  <main>
{main_html}
  </main>
</div>
</body>
</html>
'''

print("helpers ready")

# ---------- SVG illustrations (placeholders) ----------

SVG_CANDIDA = '''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van candida met pseudohyfen tussen plaveiselcellen">
  <circle cx="70" cy="120" r="38" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <circle cx="70" cy="120" r="10" fill="#5C3D82"/>
  <circle cx="140" cy="90" r="34" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <circle cx="140" cy="90" r="9" fill="#5C3D82"/>
  <path d="M40 60 C55 75 60 95 50 115 C42 132 55 150 75 158" fill="none" stroke="#C15B4A" stroke-width="3" stroke-linecap="round"/>
  <path d="M60 45 C78 55 90 70 88 90 C86 108 100 118 118 122" fill="none" stroke="#C15B4A" stroke-width="3" stroke-linecap="round"/>
  <circle cx="42" cy="58" r="3.5" fill="#C15B4A"/>
  <circle cx="52" cy="118" r="3.5" fill="#C15B4A"/>
  <circle cx="88" cy="92" r="3.5" fill="#C15B4A"/>
  <circle cx="118" cy="123" r="3.5" fill="#C15B4A"/>
</svg>'''

SVG_TRICHOMONAS = '''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van Trichomonas vaginalis tussen cellen">
  <circle cx="150" cy="60" r="30" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <circle cx="150" cy="60" r="8" fill="#5C3D82"/>
  <circle cx="60" cy="150" r="26" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <circle cx="60" cy="150" r="7" fill="#5C3D82"/>
  <path d="M95 110 C80 95 82 75 100 68 C118 61 135 72 136 92 C137 110 122 122 105 122 C100 122 97 116 95 110 Z" fill="#F6E6E2" stroke="#C15B4A" stroke-width="2"/>
  <circle cx="108" cy="95" r="6" fill="#C15B4A"/>
  <path d="M96 112 L70 128 M120 116 L140 138 M104 66 L100 44" stroke="#C15B4A" stroke-width="2" stroke-linecap="round"/>
</svg>'''

SVG_BV = '''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van een clue cell bij bacteriele vaginose">
  <circle cx="100" cy="105" r="70" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2" stroke-dasharray="3 3"/>
  <circle cx="100" cy="105" r="20" fill="#5C3D82"/>
  __DOTS__
</svg>'''

def bv_dots():
    import random
    random.seed(7)
    dots = []
    for _ in range(46):
        import math
        ang = random.uniform(0, 6.283)
        r = random.uniform(35, 68)
        cx = 100 + r * math.cos(ang)
        cy = 105 + r * math.sin(ang)
        dots.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="2.1" fill="#C15B4A"/>')
    return "\n  ".join(dots)

SVG_BV = SVG_BV.replace("__DOTS__", bv_dots())

SVG_ACTINOMYCES = '''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van een actinomyces cluster">
  <g stroke="#C15B4A" stroke-width="2.4" stroke-linecap="round">
    <path d="M100 100 L100 40"/><path d="M100 100 L140 55"/><path d="M100 100 L155 90"/>
    <path d="M100 100 L150 135"/><path d="M100 100 L115 165"/><path d="M100 100 L75 168"/>
    <path d="M100 100 L45 145"/><path d="M100 100 L38 95"/><path d="M100 100 L55 50"/>
    <path d="M100 40 L92 25"/><path d="M100 40 L112 24"/>
    <path d="M140 55 L152 42"/><path d="M45 145 L28 152"/>
  </g>
  <circle cx="100" cy="100" r="14" fill="#C15B4A" opacity="0.6"/>
  <circle cx="140" cy="150" r="20" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <circle cx="140" cy="150" r="6" fill="#5C3D82"/>
</svg>'''

SVG_HERPES = '''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van door herpes gemolde kernen">
  <circle cx="85" cy="100" r="46" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <circle cx="130" cy="95" r="42" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <circle cx="105" cy="135" r="38" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
  <path d="M70 90 C70 72 88 62 100 72 C112 62 128 70 128 88 C128 104 112 112 100 106 C88 112 70 104 70 90 Z" fill="#5C3D82"/>
  <circle cx="88" cy="86" r="5" fill="#F2F4F1" opacity="0.6"/>
  <circle cx="112" cy="90" r="5" fill="#F2F4F1" opacity="0.6"/>
</svg>'''

def abnormal_squamous_svg(nucleus_scale, halo=False, label="afwijkende plaveiselcel"):
    # nucleus_scale ~ 0.55 (ASC-US) .. 0.9 (HSIL)
    r_cell = 78
    r_nuc = r_cell * nucleus_scale
    halo_ring = ""
    if halo:
        halo_ring = f'<circle cx="100" cy="100" r="{r_nuc+16:.0f}" fill="none" stroke="#2F7A72" stroke-width="1.5" stroke-dasharray="2 3"/>'
    return f'''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van een {label}">
  <circle cx="100" cy="100" r="{r_cell}" fill="#F6E6E2" stroke="#C15B4A" stroke-width="2"/>
  {halo_ring}
  <circle cx="100" cy="100" r="{r_nuc:.0f}" fill="#5C3D82"/>
</svg>'''

SVG_ASCUS = abnormal_squamous_svg(0.42, label="ASC-US cel")
SVG_LSIL = abnormal_squamous_svg(0.5, halo=True, label="LSIL cel met perinucleaire halo")
SVG_HSIL = abnormal_squamous_svg(0.82, label="HSIL cel met hoge kern-cytoplasmaratio")

SVG_CARCINOOM = '''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van een bizar gevormde carcinoomcel">
  <path d="M40 60 C60 40 90 35 110 50 C135 68 160 60 172 85 C182 108 165 130 140 128 C150 150 130 172 108 165 C95 160 92 145 85 150 C65 165 40 150 45 128 C25 122 20 95 40 78 C30 68 32 55 40 60 Z" fill="#F6E6E2" stroke="#C15B4A" stroke-width="2"/>
  <path d="M85 80 C100 68 122 75 125 95 C128 115 112 128 95 122 C82 117 76 100 85 80 Z" fill="#5C3D82"/>
  <circle cx="103" cy="98" r="5" fill="#F2F4F1"/>
  <circle cx="60" cy="140" r="2" fill="#C15B4A" opacity="0.6"/>
  <circle cx="150" cy="70" r="2" fill="#C15B4A" opacity="0.6"/>
  <circle cx="150" cy="120" r="2" fill="#C15B4A" opacity="0.6"/>
  <circle cx="70" cy="60" r="2" fill="#C15B4A" opacity="0.6"/>
</svg>'''

SVG_AGC = '''<svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van atypische cilindercellen met verlies van hekwerkpatroon">
  <rect x="45" y="45" width="30" height="110" rx="8" fill="#F6E6E2" stroke="#C15B4A" stroke-width="2" transform="rotate(-6 60 100)"/>
  <rect x="82" y="35" width="30" height="120" rx="8" fill="#F6E6E2" stroke="#C15B4A" stroke-width="2" transform="rotate(4 97 95)"/>
  <rect x="120" y="50" width="30" height="105" rx="8" fill="#F6E6E2" stroke="#C15B4A" stroke-width="2" transform="rotate(-3 135 102)"/>
  <circle cx="62" cy="120" r="13" fill="#5C3D82"/>
  <circle cx="98" cy="108" r="16" fill="#5C3D82"/>
  <circle cx="134" cy="122" r="13" fill="#5C3D82"/>
</svg>'''

print("svgs ready")

# ---------- Content data ----------

ONT_DATA = {
    "candida": dict(
        title="Candida (schimmel)",
        intro="De meest voorkomende schimmelinfectie in een cervixuitstrijkje, meestal onschuldig maar soms met klachten van jeuk en afscheiding.",
        svg=SVG_CANDIDA,
        kenmerken=[
            "Pseudohyfen en/of gistcellen zichtbaar tussen de plaveiselcellen",
            "Pseudohyfen vormen lange, licht gebogen structuren die door elkaar heen groeien",
            "De plaveiselcellen zelf tonen meestal geen kernafwijkingen",
            "Vaak een lichte ontstekingsreactie op de achtergrond",
        ],
    ),
    "trichomonas": dict(
        title="Trichomonas vaginalis",
        intro="Een seksueel overdraagbare parasitaire infectie die vaak samengaat met een duidelijk ontstekingsbeeld.",
        svg=SVG_TRICHOMONAS,
        kenmerken=[
            "Kleine, peervormige (pyriforme) organismen van ongeveer 15–30 micron",
            "Bleekgrijze tot lichtblauwe kleuring, met een kleine excentrische kern",
            "Vaak een uitgesproken ontstekingsbeeld op de achtergrond",
            "Let op: reactieve perinucleaire halo's in plaveiselcellen kunnen hierbij ontstaan — niet verwarren met HSIL",
        ],
    ),
    "bacteriele-vaginose": dict(
        title="Bacteriële vaginose",
        intro="Een verstoring van de vaginale flora, cytologisch herkenbaar aan de zogeheten 'clue cells'.",
        svg=SVG_BV,
        kenmerken=[
            "'Clue cells': plaveiselcellen dicht bedekt met kleine coccobacillen",
            "Celgrens oogt daardoor wazig, korrelig en onscherp",
            "Weinig tot geen ontstekingsreactie, in tegenstelling tot bij Trichomonas",
            "Achtergrondflora is granulair in plaats van de staafvormige lactobacillen",
        ],
    ),
    "actinomyces": dict(
        title="Actinomyces",
        intro="Een bacteriële infectie die relatief vaak wordt gezien bij vrouwen met een spiraaltje (IUD).",
        svg=SVG_ACTINOMYCES,
        kenmerken=[
            "'Wolachtige' clusters van fijne, vertakte filamenten ('cotton-ball'-beeld)",
            "Vaak geassocieerd met langdurig IUD-gebruik",
            "Uitgesproken ontstekingsreactie met veel granulocyten",
            "Kan gepaard gaan met reactieve celveranderingen in de omgeving",
        ],
    ),
    "herpes-simplex": dict(
        title="Herpes simplex effect",
        intro="Virale celveranderingen die kenmerkend zijn voor een actieve HSV-infectie en goed te herkennen zijn in cytologie.",
        svg=SVG_HERPES,
        kenmerken=[
            "Multinucleaire cellen met tegen elkaar aangedrukte ('gemolde') kernen",
            "Kernen met een mat-glazen ('ground glass') uiterlijk",
            "Soms eosinofiele intranucleaire inclusies omgeven door een heldere halo",
            "Vaak een duidelijke ontstekingsreactie en celschade in de omgeving",
        ],
    ),
}
ONT_ORDER = [k for k, _ in ONTSTEKINGEN]

AFW_DATA = {
    "asc-us": dict(
        title="ASC-US",
        subtitle="Atypische plaveiselcellen van onbepaalde betekenis",
        svg=SVG_ASCUS,
        intro="De lichtste categorie plaveiselcelafwijking: net buiten het normale beeld, maar onvoldoende voor een eenduidige diagnose.",
        kenmerken=[
            "Lichte kernvergroting, ongeveer 2,5–3× de normale kerngrootte",
            "Lichte hyperchromasie (donkerder aankleuring van de kern)",
            "Minimale onregelmatigheid van de kernmembraan",
            "Kern-cytoplasmaratio licht verhoogd, maar onvoldoende voor LSIL",
        ],
    ),
    "lsil": dict(
        title="LSIL",
        subtitle="Laaggradige squameuze intra-epitheliale laesie",
        svg=SVG_LSIL,
        intro="Past bij een actieve HPV-infectie; de veranderingen zijn duidelijker dan bij ASC-US.",
        kenmerken=[
            "Duidelijke kernvergroting, meer dan 3× de normale kerngrootte",
            "Hyperchromasie met onregelmatige kernmembraan",
            "Vaak een perinucleaire halo (koilocytose), passend bij HPV-effect",
            "Kern-cytoplasmaratio nog relatief laag door het nog aanwezige cytoplasma",
        ],
    ),
    "hsil": dict(
        title="HSIL",
        subtitle="Hooggradige squameuze intra-epitheliale laesie",
        svg=SVG_HSIL,
        intro="Een premaligne afwijking met een duidelijk hogere kern-cytoplasmaratio dan LSIL — vraagt om vervolgonderzoek.",
        kenmerken=[
            "Sterk verhoogde kern-cytoplasmaratio door weinig resterend cytoplasma",
            "Onregelmatige, hyperchromatische kern met grillige membraan",
            "Cellen liggen vaak los of in syncytiale (samenhangende) groepen",
            "Kleinere celgrootte dan bij LSIL, ondanks de grotere kern",
        ],
    ),
    "plaveiselcelcarcinoom": dict(
        title="Plaveiselcelcarcinoom",
        subtitle="Invasief plaveiselcelcarcinoom",
        svg=SVG_CARCINOOM,
        intro="De meest uitgesproken afwijking in deze reeks, met bizarre celvormen en vaak een kenmerkende achtergrond.",
        kenmerken=[
            "Bizarre celvormen: sliert-, spoel- of 'tadpole'-vormig",
            "Sterk hyperchromatische, onregelmatige kernen met macronucleoli",
            "'Tumordiathese' op de achtergrond: een mengsel van bloed en necrotisch debris",
            "Grote variatie in celgrootte en -vorm binnen hetzelfde preparaat",
        ],
    ),
    "agc": dict(
        title="Atypische cilindercellen (AGC)",
        subtitle="Atypical Glandular Cells",
        svg=SVG_AGC,
        intro="Afwijkingen in het cilindrisch (klier)epitheel in plaats van het plaveiselepitheel — vraagt om een net andere blik.",
        kenmerken=[
            "Kernvergroting en kernoverlap binnen de cilindrische cellen",
            "Verlies van het regelmatige 'hekwerk'-patroon uit het normale beeld",
            "'Feathering': uitwaaierende celranden aan de rand van een celgroep",
            "Soms zichtbare nucleoli en verdikt chromatine",
        ],
    ),
}
AFW_ORDER = [k for k, _ in AFWIJKINGEN]

print("content ready")

# ---------- Page writers ----------

def write(path, content):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)

def kenmerken_list(items):
    lis = "\n".join(f"          <li>{k}</li>" for k in items)
    return f'<ul class="kenmerken">\n{lis}\n        </ul>'

# --- single infection / abnormality page ---

def single_page(kind, key, prefix_style, prefix_root, prefix_cervix, sidebar_html, prev_link, next_link, tag_text):
    if kind == "ont":
        d = ONT_DATA[key]
        crumb = "Ontstekingen &amp; infecties"
    else:
        d = AFW_DATA[key]
        crumb = "Epitheelafwijkingen"

    subtitle_html = f'<p class="lede">{d.get("subtitle","")}</p>' if d.get("subtitle") else ""
    main = f'''    <p class="eyebrow">Cervix / gynaecologisch · {crumb}</p>
    <h1>{d["title"]}</h1>
    {subtitle_html}
    <p class="lede">{d["intro"]}</p>

    <article class="specimen">
      <figure class="specimen__figure">
        {d["svg"]}
        <span class="specimen__caption">Placeholder — vervang met eigen microscoopfoto</span>
      </figure>
      <div>
        <div class="specimen__meta"><span class="tag {tag_text[1]}">{tag_text[0]}</span></div>
        <h3>Cytologische kenmerken</h3>
        {kenmerken_list(d["kenmerken"])}
        <a class="compare-link" href="{prefix_cervix}normale-cellen.html">↑ Vergelijk met de normale cellen</a>
      </div>
    </article>

    <nav class="page-nav">
      {prev_link}
      {next_link}
    </nav>'''
    return page_shell(f'{d["title"]} | Cytologie Atlas', prefix_style, sidebar_html, main)

def build_series(kind, order, data, folder):
    for i, key in enumerate(order):
        sidebar = cervix_sidebar(2, f"{kind}:{key}")
        prev_html = "<span></span>"
        next_html = "<span></span>"
        if i > 0:
            pk = order[i-1]
            prev_html = f'<a href="{pk}.html">← {data[pk]["title"]}</a>'
        else:
            prev_html = f'<a href="../normale-cellen.html">← Normale cellen</a>'
        if i < len(order) - 1:
            nk = order[i+1]
            next_html = f'<a href="{nk}.html">{data[nk]["title"]} →</a>'
        else:
            other = "afwijkingen/asc-us.html" if kind == "ont" else None
            if kind == "ont":
                next_html = '<a href="../afwijkingen/asc-us.html">Verder naar epitheelafwijkingen →</a>'
            else:
                next_html = '<a href="../index.html">Terug naar overzicht cervix →</a>'

        tag_text = ("Infectie", "tag--alert") if kind == "ont" else ("Afwijkend", "tag--alert")
        html = single_page(kind, key, "../../style.css", "../../index.html", "../", sidebar, prev_html, next_html, tag_text)
        write(f"cervix/{folder}/{key}.html", html)

build_series("ont", ONT_ORDER, ONT_DATA, "ontstekingen")
build_series("afw", AFW_ORDER, AFW_DATA, "afwijkingen")

print("series done")

# --- cervix/normale-cellen.html ---

sidebar_normal = cervix_sidebar(1, "normaal")
main_normal = '''    <p class="eyebrow">Cervix / gynaecologisch · Module 1</p>
    <h1>Hoe zien cervixcellen er normaal uit?</h1>
    <p class="lede">Het vertrekpunt voor deze hele module: voor je ontstekingen of epitheelafwijkingen kunt herkennen, moet dit beeld vertrouwd aanvoelen.</p>

    <article class="specimen" id="plaveiselcellen">
      <figure class="specimen__figure">
        <svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van een normale plaveiselepitheelcel">
          <circle cx="100" cy="100" r="80" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
          <circle cx="100" cy="100" r="22" fill="#5C3D82"/>
        </svg>
        <span class="specimen__caption">Placeholder — vervang met eigen microscoopfoto</span>
      </figure>
      <div>
        <div class="specimen__meta"><span class="tag">Normaal</span></div>
        <h3>Plaveiselepitheelcellen</h3>
        <ul class="kenmerken">
          <li>Grote, platte cel met veel cytoplasma ten opzichte van de kern</li>
          <li>Kern klein, rond tot ovaal, gelijkmatig en centraal gelegen</li>
          <li>Celgrens scherp en regelmatig afgelijnd</li>
          <li>Chromatine fijn verdeeld, geen opvallende kernlichaampjes</li>
        </ul>
      </div>
    </article>

    <article class="specimen" id="cilindercellen">
      <figure class="specimen__figure">
        <svg viewBox="0 0 200 200" role="img" aria-label="Illustratie van normale endocervicale cilindercellen">
          <rect x="55" y="40" width="30" height="120" rx="8" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
          <rect x="90" y="40" width="30" height="120" rx="8" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
          <rect x="125" y="40" width="30" height="120" rx="8" fill="#E4F0EE" stroke="#2F7A72" stroke-width="2"/>
          <circle cx="70" cy="135" r="10" fill="#5C3D82"/>
          <circle cx="105" cy="135" r="10" fill="#5C3D82"/>
          <circle cx="140" cy="135" r="10" fill="#5C3D82"/>
        </svg>
        <span class="specimen__caption">Placeholder — vervang met eigen microscoopfoto</span>
      </figure>
      <div>
        <div class="specimen__meta"><span class="tag">Normaal</span></div>
        <h3>Endocervicale cilindercellen</h3>
        <ul class="kenmerken">
          <li>Langwerpige, zuilvormige cellen, vaak in een rij naast elkaar ("hekwerk")</li>
          <li>Kern ovaal en aan de basis van de cel gelegen</li>
          <li>Cytoplasma fijn granulair, soms met zichtbare slijmvorming</li>
          <li>Regelmatige rangschikking binnen het weefselverband</li>
        </ul>
      </div>
    </article>

    <nav class="page-nav">
      <a href="index.html">← Cervix overzicht</a>
      <a href="ontstekingen/candida.html">Verder naar ontstekingen &amp; infecties →</a>
    </nav>'''

write("cervix/normale-cellen.html", page_shell("Normale cellen · Cervix | Cytologie Atlas", "../style.css", sidebar_normal, main_normal))

# --- cervix/index.html (hub) ---

sidebar_hub = cervix_sidebar(1, "hub")

def mini_cards(items, folder):
    lis = []
    for key, title in items:
        d = ONT_DATA[key] if folder == "ontstekingen" else AFW_DATA[key]
        lis.append(f'''      <li>
        <a class="organ-card" href="{folder}/{key}.html">
          <h3>{title}</h3>
          <p>{d["intro"]}</p>
        </a>
      </li>''')
    return "\n".join(lis)

main_hub = f'''    <p class="eyebrow">Orgaanmodule</p>
    <h1>Cervix / gynaecologisch</h1>
    <p class="lede">Begin bij de normale cellen, en verken van daaruit de ontstekingen, infecties en epitheelafwijkingen die je in een cervixuitstrijkje kunt tegenkomen.</p>

    <h2>Basis van dit orgaan</h2>
    <ol class="modules">
      <li>
        <a class="module-card" href="normale-cellen.html">
          <span class="module-card__num">01</span>
          <span>
            <h2 class="module-card__title">Normale cellen</h2>
            <p class="module-card__desc">Plaveisel- en cilindercellen zoals ze er in een gezond preparaat uitzien.</p>
          </span>
          <span class="module-card__go">Bekijk →</span>
        </a>
      </li>
    </ol>

    <h2>Ontstekingen &amp; infecties</h2>
    <ul class="organ-list">
{mini_cards(ONTSTEKINGEN, "ontstekingen")}
    </ul>

    <h2>Epitheelafwijkingen</h2>
    <ul class="organ-list">
{mini_cards(AFWIJKINGEN, "afwijkingen")}
    </ul>

    <nav class="page-nav">
      <a href="../index.html">← Alle organen</a>
      <a href="normale-cellen.html">Start bij normale cellen →</a>
    </nav>'''

write("cervix/index.html", page_shell("Cervix / gynaecologisch | Cytologie Atlas", "../style.css", sidebar_hub, main_hub))

print("cervix hub + normal done")

# --- root index.html ---

sidebar_root_index = root_sidebar("index")
main_index = '''    <p class="eyebrow">Cytologie · zelfstudie</p>
    <h1>Leer cellen lezen zoals je een preparaat leest: rustig, laag voor laag.</h1>
    <p class="lede">Begin bij de basis, en verdiep je daarna per orgaan in het normale beeld, de ontstekingen en de afwijkingen die daarbij horen.</p>

    <h2>Basis</h2>
    <ol class="modules">
      <li>
        <a class="module-card" href="basis.html">
          <span class="module-card__num">01</span>
          <span>
            <h2 class="module-card__title">De microscoop instellen</h2>
            <p class="module-card__desc">Van klaarzetten tot scherpstellen: de basishandelingen die elk goed preparaat vooraf gaan.</p>
          </span>
          <span class="module-card__go">Start →</span>
        </a>
      </li>
    </ol>

    <h2>Per orgaan</h2>
    <ul class="organ-list">
      <li>
        <a class="organ-card" href="cervix/index.html">
          <h3>Cervix / gynaecologisch</h3>
          <p>Normale cellen, 5 ontstekingen/infecties en 5 epitheelafwijkingen (ASC-US t/m carcinoom).</p>
        </a>
      </li>
      <li>
        <span class="organ-card organ-card--soon">
          <h3>Meer organen</h3>
          <p>Longen, schildklier, blaas, borst — volgen naarmate de atlas groeit.</p>
        </span>
      </li>
    </ul>'''

write("index.html", page_shell("Cytologie Atlas", "style.css", sidebar_root_index, main_index))

# --- basis.html (was microscoop.html content, new nav) ---

sidebar_basis = root_sidebar("basis")
main_basis = '''    <p class="eyebrow">Basis</p>
    <h1>De microscoop instellen</h1>
    <p class="lede">Voordat je iets over cellen kunt zeggen, moet het beeld kloppen. Deze zes stappen zorgen voor een scherp, goed belicht beeld waarop je betrouwbaar kunt beoordelen.</p>

    <ol class="steps">
      <li class="step">
        <span class="step__num" aria-hidden="true"></span>
        <div>
          <h3>Toestel klaarzetten</h3>
          <p>Zet de microscoop op een stabiele ondergrond, sluit de voeding aan en zet het preparaat vast op het objecttafeltje met de dekglasplaat naar boven.</p>
        </div>
      </li>
      <li class="step">
        <span class="step__num" aria-hidden="true"></span>
        <div>
          <h3>Oculairs instellen</h3>
          <p>Stel de interpupillaire afstand in tot je één samengevoegd beeld ziet. Corrigeer daarna eventueel het diopter op het verstelbare oculair voor eventueel verschil tussen je ogen.</p>
        </div>
      </li>
      <li class="step">
        <span class="step__num" aria-hidden="true"></span>
        <div>
          <h3>Grofinstelling scherpstellen</h3>
          <p>Begin op de laagste vergroting (bijv. 4x of 10x). Gebruik de grofinstelling om het beeld ruwweg scherp te krijgen, kijkend van opzij zodat het objectief het preparaat niet raakt.</p>
        </div>
      </li>
      <li class="step">
        <span class="step__num" aria-hidden="true"></span>
        <div>
          <h3>Fijninstelling scherpstellen</h3>
          <p>Werk daarna met de fijninstelling voor een scherp beeld. Herhaal dit telkens wanneer je naar een hogere vergroting overschakelt.</p>
        </div>
      </li>
      <li class="step">
        <span class="step__num" aria-hidden="true"></span>
        <div>
          <h3>Belichting instellen</h3>
          <p>Stel het diafragma en de condensor af op de gekozen vergroting: te veel licht laat details verdwijnen, te weinig licht geeft te weinig contrast. Bouw dit rustig op naarmate je verder inzoomt.</p>
        </div>
      </li>
      <li class="step">
        <span class="step__num" aria-hidden="true"></span>
        <div>
          <h3>Vergroting opbouwen</h3>
          <p>Werk stap voor stap naar de hogere objectieven (bijv. 10x → 40x → olie-immersie 100x). Stel steeds opnieuw scherp met de fijninstelling voor je verder gaat.</p>
        </div>
      </li>
    </ol>

    <div class="callout">
      <strong>Veelgemaakte fouten:</strong> direct op hoge vergroting beginnen, de grofinstelling gebruiken op hoge vergroting (risico op botsing met het preparaat), en te fel licht waardoor kernstructuren minder goed zichtbaar worden.
    </div>

    <nav class="page-nav">
      <a href="index.html">← Overzicht</a>
      <a href="cervix/index.html">Verder naar Cervix / gynaecologisch →</a>
    </nav>'''

write("basis.html", page_shell("Basis — De microscoop instellen | Cytologie Atlas", "style.css", sidebar_basis, main_basis))

print("root pages done")
