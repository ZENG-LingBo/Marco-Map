"""Build demo/data/fries-tartaria.json, the reading edition of the manuscript "Tab. mod. Tartarie" (c. 1525).

    python scripts/build_fries.py ../maps-dec09/data/fries_doc_tables.json

Sent by Prof. Caboara on 8 Dec 2026 as three files: the recto (map, "RareBooksNr2(40x60).jpg"),
the verso (text, "Tartary,verso.FM 2011.jpg") and a study of the sheet ("Tab.Tart.Text.UK.PM.doc",
dated 9 Dec 2011). The texts here are the study's own: Appendix I (every name and note on the map,
with its identification, source and comments) and Appendix II (the text on the back, in a
diplomatic transcription, a normalised text and a translation). The two tables were read out of
the Word file into fries_doc_tables.json. Nothing is machine-read; the boxes were placed by eye by
Claude Opus 5.5 on 9 Dec 2026 and are approximate.
"""
import json
import sys
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent / "demo"
OUT = DEMO / "data" / "fries-tartaria.json"
MAP_W, MAP_H = 5316, 4000
TEXT_W, TEXT_H = 3810, 2534

# Boxes on the recto, in the order of the study's Appendix I (x0, y0, x1, y1, full-size pixels).
BOXES = [
    (950, 630, 1150, 750), (1456, 826, 1617, 862), (1547, 945, 1666, 980), (1701, 1015, 1845, 1050),
    (1928, 966, 2012, 997), (857, 980, 1428, 1030), (1579, 1215, 1757, 1253), (725, 1414, 980, 1459),
    (1463, 1641, 1715, 1687), (1700, 1490, 1915, 1530), (1750, 1800, 1920, 1960), (1372, 1393, 1484, 1425),
    (1347, 1540, 1477, 1575), (1327, 1649, 1421, 1677), (1176, 1869, 1253, 1901), (1547, 1883, 1687, 1918),
    (815, 1851, 987, 1946), (1113, 2013, 1400, 2058), (1642, 2131, 1836, 2163), (570, 2350, 1130, 2775),
    (1397, 2400, 1733, 2443), (533, 2544, 693, 2573), (730, 2473, 842, 2504), (1056, 2420, 1200, 2451),
    (1286, 2549, 1373, 2580), (1533, 2547, 1629, 2580), (1166, 2607, 1240, 2787), (1526, 2780, 1720, 2827),
    (1881, 2637, 1979, 2696), (1380, 2911, 1480, 2944), (546, 2953, 797, 3073), (890, 2887, 1133, 3060),
    (1453, 3157, 1740, 3193), (1620, 560, 2530, 615), (2508, 945, 2806, 987), (2163, 1029, 2526, 1127),
    (2519, 1215, 2827, 1253), (2216, 1379, 2938, 1505), (2261, 1701, 2638, 1743), (3270, 1810, 3602, 1848),
    (2422, 1876, 2589, 1915), (2025, 2171, 2312, 2211), (1885, 2287, 2345, 2433), (2325, 2567, 2665, 2600),
    (2295, 2797, 2618, 2867), (1872, 2827, 2185, 2907), (2192, 2987, 2428, 3024), (2678, 3149, 2825, 3180),
    (3490, 3200, 3970, 3260), (1730, 3250, 2050, 3300), (3465, 640, 3950, 695), (3370, 1015, 4250, 1355),
    (4420, 830, 4760, 1430), (3320, 1535, 3925, 1595), (3030, 1995, 4030, 2080), (2956, 2904, 3225, 3007),
    (4504, 1806, 4737, 1845), (4472, 1960, 4730, 2009), (3941, 2300, 4737, 2573), (4080, 2995, 4720, 3345),
    (4568, 3207, 4744, 3243),
]
TITLE_BOX = (2030, 287, 3253, 371)

# The back: p. 1 (right half of the photograph) holds the title and parts I and II; p. 4 (left half)
# finishes part II and holds part III. Part II breaks between the pages in mid-sentence.
BACK_BOXES = {"title": (2310, 524, 3130, 600), "I": (2302, 633, 3189, 1436), "IIa": (2302, 1410, 3189, 2128),
              "IIb": (650, 338, 1562, 1035), "III": (650, 1000, 1562, 1185)}
BACK_LABELS = {"title": "p. 1: Title", "I": "p. 1: Contarini's journey to the Dnieper (part I)",
               "IIa": "p. 1: The Tartars and the Scythians (part II)", "IIb": "p. 4: Griffins, Arimaspi and Magog (part II, continued)",
               "III": "p. 4: From the Dnieper to Caffa (part III)"}

PLACE_KINDS = {"Town", "River", "Source", "Lake"}


def region(b):
    x0, y0, x1, y1 = b
    return {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0}


def split(text, marks):
    """Split text at the first occurrence of each mark, in order."""
    parts, rest = [], text
    for m in marks:
        i = rest.index(m)
        parts.append(rest[:i].strip())
        rest = rest[i:]
    parts.append(rest.strip())
    return parts


def back_parts(dipl, norm, eng):
    dipl = dipl.replace("CHANGE OF PAGE", "").strip()
    d = split(dipl, ["Tartari nanq", "in plaustris", "Tranato"])
    n = split(norm, ["Tartari nanque", "Uxores et filios", "Tranato"])
    e = split(eng, ["The Tartars living", "Wifes and sons", "Having swum"])
    clean = lambda s: "\n".join(l.strip() for l in s.replace(" | ", "\n").splitlines() if l.strip())
    return {k: (clean(d[i]), " ".join(n[i].split()), " ".join(e[i].split())) for i, k in enumerate(["I", "IIa", "IIb", "III"])}


def main(tables):
    t = json.loads(Path(tables).read_text(encoding="utf-8"))
    names = t["names"]
    assert len(names) == len(BOXES), (len(names), len(BOXES))
    src = "From the study of this sheet sent by Prof. Caboara (Appendix I; draft dated 9 Dec 2011). Box placed by eye, approximate."
    anns = [{
        "id": "m001", "view": "map", "category": "cartouche", "tour": True, "confidence": "high",
        "label": {"en": "Title"}, "region": region(TITLE_BOX),
        "text": {"lang": "la", "original": "TAB. MOD. TARTARIE", "expanded": "Tabula moderna Tartariae",
                 "translation": "Modern map of Tartary", "commentary": "The title on the banderole above the map. The back of the sheet repeats it as TAB. MO. TARTARIĘ.",
                 "source": [src]},
    }]
    for i, (n, b) in enumerate(zip(names, BOXES)):
        kind = n["kind"]
        q = n["quotation"]
        note = "note" in kind.lower()
        cat = "inscription" if note else ("placename" if kind in PLACE_KINDS else "toponym")
        expanded = " ".join(q.replace("|", " ").split())
        raw = n["identification"].strip()
        ident = raw.strip("“”\"") if raw and raw != "?" else expanded
        comm = [f"{kind}." + (f" Identification: {n['identification']}." if n["identification"] and not note else "")]
        if n["source"]:
            comm.append("Source: " + n["source"].replace("\n", "; ") + ".")
        if n["comments"]:
            comm.append(n["comments"].replace("\n", " "))
        label = expanded if len(expanded) <= 40 else expanded[:38].rsplit(" ", 1)[0] + " …"
        anns.append({
            "id": f"m{i + 2:03d}", "view": "map", "category": cat, "tour": note, "confidence": "high",
            "label": {"la": expanded, "en": label if note else (ident if len(ident) < 40 else expanded)},
            "region": region(b), "region_approx": True,
            "text": {"lang": "la", "original": q.replace(" | ", "\n").replace("|", "\n"), "expanded": expanded,
                     "translation": ident if note else (raw if raw and raw != "?" else "(not identified)"),
                     "commentary": " ".join(comm).replace("..", "."), "source": [src]},
        })
    head, body = t["back"][0], t["back"][1]
    parts = back_parts(*body)
    bsrc = "From the study of this sheet sent by Prof. Caboara (Appendix II: diplomatic transcription, normalised text and translation; draft dated 9 Dec 2011). Box placed by eye."
    anns.append({
        "id": "b00", "view": "text", "category": "passage", "tour": True, "confidence": "high",
        "label": {"en": BACK_LABELS["title"]}, "region": region(BACK_BOXES["title"]),
        "text": {"lang": "la", "original": head[0].strip(), "expanded": head[1].strip(), "translation": head[2].strip().capitalize().replace("tartary", "Tartary"),
                 "commentary": "", "source": [bsrc]},
    })
    notes = {"IIa": "The page ends in mid-sentence (“uxores et filios una”); the sentence goes on at the top of p. 4. The normalised text and the translation of that sentence are given with p. 4.",
             "I": "The study (p. 274 ff.) shows that this part summarises Contarini's own account of his journey through Germany and Poland to the Dnieper.",
             "III": "The study notes that the last words, “Subsequens edocet tabula”, literally “the following map shows it”, may mean “the map shows what follows”; neither is true of this map."}
    for k, (dip, nor, eng) in parts.items():
        anns.append({
            "id": f"b{len([a for a in anns if a['view'] == 'text']):02d}", "view": "text", "category": "passage", "tour": True,
            "confidence": "high", "label": {"en": BACK_LABELS[k]}, "region": region(BACK_BOXES[k]),
            "text": {"lang": "la", "original": dip, "expanded": nor, "translation": eng, "commentary": notes.get(k, ""), "source": [bsrc]},
        })
    n_notes = sum(a["category"] == "inscription" for a in anns)
    out = {
        "_comment": "Generated by scripts/build_fries.py from the study sent by Prof. Caboara (Appendices I and II). Boxes by eye, approximate.",
        "id": "fries-tartaria",
        "title": {"la": "Tab. mod. Tartarie", "en": "Modern Map of Tartary"},
        "short": {"en": "Tabula moderna Tartariae, c. 1525"},
        "creator": "Anonymous manuscript, after the Strasbourg Ptolemy maps of Waldseemüller and Fries",
        "date": "c. 1525 (not before 1524)",
        "notice": "The transcriptions, identifications and translations are those of the study of this sheet sent by Prof. Caboara, not a machine reading. The boxes on the map were placed by eye and are approximate.",
        "catalogue": {
            "repository": "Frits Muller (private collection)",
            "reference": "Manuscript map in brown ink on a sheet of 40 × 54 cm folded into four pages; map 32 × 47 cm. Sheet number 27 on p. 1",
            "extent": "Map (pp. 2–3), and a Latin text on Ambrogio Contarini and the Tartars (pp. 1 and 4)",
            "digitised": f"Map {MAP_W:,} × {MAP_H:,} px; back {TEXT_W:,} × {TEXT_H:,} px (photographs supplied by Prof. Caboara)",
            "credit": "Images: Frits Muller collection, by courtesy of Prof. Marco Caboara",
        },
        "description": "\n".join([
            "A manuscript map headed TAB. MOD. TARTARIE, “Modern map of Tartary”, drawn in brown ink in a trapezoidal projection from 50° to 75° N. It reaches from Norway and the Baltic to the Caspian and the Syr Darya. According to the study of the sheet, it is the first map made of Tartary as a region of its own. Its names and notes are copied almost entirely from Waldseemüller's Carta marina of 1516, with additions from his world map of 1507, Ptolemy (Asia II and VII) and Pomponius Mela. It cannot be earlier than 1524, the year of the second edition of Ambrogio Contarini's travels, which it uses.",
            f"All {len(names)} names and notes on the map can be read in the panel, each with the study's identification, source and comments; the {n_notes} notes are in the tour.",
            "Turn the sheet over for the Latin text on the back: Contarini's journey as Venetian envoy to Persia (1474–1477), with notes on the Tartars and Scythians gathered from Pomponius Mela, Solinus, Justin and Josephus. It is given in the study's diplomatic transcription, its normalised text and its English translation.",
        ]),
        "quiet": ["placename"],
        "categories": {"toponym": "Regions, peoples, seas and mountains", "inscription": "Note", "placename": "Towns and rivers"},
        "views": [
            {"id": "map", "label": {"en": "Map"}, "tileSource": "tiles/fries-tartaria-map.dzi", "width": MAP_W, "height": MAP_H},
            {"id": "text", "label": {"en": "Back: pp. 4 and 1"}, "tileSource": "tiles/fries-tartaria-text.dzi", "width": TEXT_W, "height": TEXT_H},
        ],
        "annotations": anns,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(names)} names and notes ({n_notes} notes), {sum(a['view'] == 'text' for a in anns)} passages -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
