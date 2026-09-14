# Cytologie Atlas — structuur

Statische HTML/CSS-site, geen server of build-tools nodig. Open `index.html` om te bekijken.

## Opbouw

```
index.html                     Overzicht: Basis + Organen
basis.html                     Basismodule: microscoop instellen
style.css                      Alle opmaak, gedeeld door elke pagina

cervix/
  index.html                   Hub voor het orgaan Cervix / gynaecologisch
  normale-cellen.html          Normale plaveisel- en cilindercellen
  ontstekingen/
    candida.html
    trichomonas.html
    bacteriele-vaginose.html
    actinomyces.html
    herpes-simplex.html
  afwijkingen/
    asc-us.html
    lsil.html
    hsil.html
    plaveiselcelcarcinoom.html
    agc.html
```

## Een orgaan-pagina bewerken

Elke ontsteking/afwijking is een eigen bestand met steeds dezelfde opbouw: titel, korte intro, een `<figure>` met plaatje, en een kenmerken-lijst. Vervang de `<svg>...</svg>` door een eigen foto:

```html
<img src="../images/candida.jpg" alt="Candida pseudohyfen tussen plaveiselcellen">
```

Zet je foto's in een map `images/` binnen `cervix/` (zelf aan te maken).

## Een nieuwe ontsteking/afwijking toevoegen

1. Kopieer een bestaand bestand in `cervix/ontstekingen/` of `cervix/afwijkingen/`
2. Pas titel, intro, plaatje en kenmerken aan
3. Voeg een link toe aan de zijbalk — die staat bovenaan in elk HTML-bestand, in het blok met `nav-sublist`. Dit moet in **alle** pagina's van dat orgaan worden bijgewerkt (elke pagina heeft zijn eigen kopie van de zijbalk).
4. Werk de "vorige/volgende"-links onderaan de betreffende pagina's bij

## Een nieuw orgaan toevoegen

1. Maak een map `longen/` (of het orgaan van je keuze) met dezelfde structuur als `cervix/`: `index.html`, `normale-cellen.html`, `ontstekingen/`, `afwijkingen/`
2. Voeg het orgaan toe aan de lijst in de root `index.html`, onder "Per orgaan"
3. Gebruik `cervix/index.html` als voorbeeld voor de hub-pagina van het nieuwe orgaan

## Online zetten

Statische bestanden — te hosten via bijvoorbeeld GitHub Pages, Netlify, Surge, of een eigen server.

## Herbouwen met het generatiescript

`generate.py` (in deze map) bevat de inhoud van alle cervix-pagina's als Python-data en genereert de HTML. Handig als je liever content in een lijst aanpast dan in losse HTML-bestanden: pas de `ONT_DATA`/`AFW_DATA`-dictionaries aan en run `python3 generate.py` opnieuw.
