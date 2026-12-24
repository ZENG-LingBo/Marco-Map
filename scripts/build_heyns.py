"""Build demo/data/heyns-1577.json, the reading edition of Heyns's Tartaria (1577) in the Munich copy.

    python scripts/build_heyns.py ../maps-dec09/ready/heyns-1577/heyns_atlas.txt

Prof. Caboara sent on 8 Dec 2026 the Munich image of the map ("1577 Heyns Munich.jpg", p. 99,
signature O3), a PDF with the atlas's text page and another copy of the map, and two Word files he
made earlier with Claude and revised: "In map Text transcription.docx" (the texts and a selection of
names on the map) and "Atlas transcription.docx" (the text page, Latin and English). Those are the
texts used here; heyns_atlas.txt is the second file as plain text. The text page is the PDF's first
page, turned upright. Boxes were placed by eye by Claude Opus 5.5 on 9 Dec 2026 and are approximate.
"""
import json
import re
import sys
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent / "demo"
OUT = DEMO / "data" / "heyns-1577.json"
MAP_W, MAP_H = 1655, 1283
TEXT_W, TEXT_H = 2788, 1998

# (key, category, original, translation, box x0 y0 x1 y1, note)
MAP_TEXTS = [
    ("title", "cartouche", "Tartariae siue magni Chami regni typus", "Map of Tartary, or the kingdom of the Great Khan", (1142, 176, 1395, 309), ""),
    ("ocean", "inscription", "Oceanus Scythicus dulcis est Plinio auctore qui multas in eo insulas esse dicit, ut etiam M. Paul. venetus, sed neuter neq[ue] situm neq[ue] numerum tradit.",
     "The Scythian Ocean is fresh (sweet) according to Pliny, who says there are many islands in it, as does also Marco Polo the Venetian; but neither hands down [reports] either their location or their number.", (722, 342, 1235, 491), ""),
    ("japan", "inscription", "Iapan insula a M. Paulo Veneto Zipangri dicta, olim a magno Cham bello petita, sed frustra.",
     "The island of Japan, called Zipangri (Cipangu) by Marco Polo the Venetian, was once sought in war by the Great Khan, but in vain.", (1114, 860, 1406, 1042),
     "On this scan the engraving seems to read “dicta olim Chesa(?) magno Cham olim bello petita sed frustra”; the project file gives the sense. To be checked on a better image."),
    ("head", "colophon", "TARTARIA.", "Tartary", (612, 66, 1004, 127), "The running head of the atlas page, above the map. The page number is 99."),
]
NAMES = [
    ("Europae", "Europe", (204, 176, 403, 237)),
    ("Septentrio", "North", (745, 165, 1075, 221)),
    ("Oriens", "East", (1351, 353, 1390, 618)),
    ("Americae vel novi orbis pars", "America, or part of the New World", (1070, 485, 1379, 618)),
    ("Regni Persiae Conf[inium]", "Border of the Kingdom of Persia", (165, 783, 502, 860)),
    ("Indiae Pars", "Part of India", (193, 943, 474, 1015)),
    ("Barguregio palustris", "The marshy region of Bargu", (452, 408, 673, 502)),
    ("Chorsa desertum", "The Chorsa desert", (574, 552, 717, 640)),
    ("Arsareth deserta", "The Arsareth deserts", (772, 590, 905, 662)),
    ("Mare Caspium", "Caspian Sea", (171, 574, 276, 794)),
    ("Imaus mons qui Caucasus", "Mount Imaus, which [is] the Caucasus", (160, 844, 386, 971)),
    ("Streto di anian", "Strait of Anian", (905, 496, 1048, 761)),
    ("Chremissorum horda", "Horde of the Cheremis", (574, 210, 827, 397)),
    ("Soloski monasterium", "Soloski monastery", (436, 165, 667, 193)),
    ("Pinego", "Pinega", (375, 226, 452, 259)),
    ("Pechora", "Pechora", (463, 259, 563, 298)),
    ("Chesolites", "Chesolites", (458, 527, 563, 557)),
    ("Caracora[m]", "Karakorum", (596, 640, 695, 695)),
    ("Cabalu", "Khanbaliq (Beijing)", (634, 761, 706, 789)),
    ("Samarcand", "Samarkand", (353, 601, 491, 667)),
    ("Turfan", "Turfan", (502, 822, 601, 855)),
    ("Sierra nevada", "Sierra Nevada", (1081, 706, 1246, 805)),
    ("Tziguas", "Tziguas", (1224, 656, 1280, 728)),
    ("Chicicich", "Chicicich", (1246, 761, 1335, 871)),
    ("Corganzu", "Corganzu", (860, 1004, 982, 1031)),
]
# The project file's notes on names, kept with the name.
NAME_NOTES = {
    "Imaus mons qui Caucasus": "The project file lists “Imaus mons & Caucasus”; the engraving seems to read “Imaus mons qui Caucasus”.",
    "Samarcand": "Engraved “Samarg magni Tamber.”, i.e. Samarcanda, seat of the great Tamerlane, as on Ortelius's map.",
    "Mare Caspium": "Engraved “Mare Casp(i)um” along the left edge.",
    "Chremissorum horda": "On this scan the first word may read “Cremissorum”.",
}
BACK_BOXES = [(1188, 102, 1634, 167), (194, 177, 2499, 428), (194, 428, 2499, 1060), (194, 1060, 2499, 1692)]
BACK_LABELS = ["Title", "What Tartary is", "The Tartars: hordes, customs, the iron nail", "Tangut, Cathay, Cambalu and Quinsai"]


def region(b):
    x0, y0, x1, y1 = b
    return {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0}


def paragraphs(block):
    return [" ".join(p.split()) for p in re.split(r"\n\s*\n", block.strip()) if p.strip()]


def main(atlas_txt):
    s = Path(atlas_txt).read_text(encoding="utf-8")
    la = paragraphs(s.split("Latin Transcription", 1)[1].split("English Translation", 1)[0])
    en = paragraphs(s.split("English Translation", 1)[1].split("Notes:", 1)[0])
    assert len(la) == len(en) == 3, (len(la), len(en))
    team = "Transcription and translation from the project file Prof. Caboara made with Claude and revised (“In map Text transcription”)."
    anns = []
    for key, cat, orig, tr, box, note in MAP_TEXTS:
        anns.append({"id": f"m{len(anns) + 1:03d}", "view": "map", "category": cat, "tour": True, "confidence": "high",
                     "label": {"en": {"title": "Title", "ocean": "The Scythian Ocean", "japan": "Japan, Zipangri", "head": "Running head"}[key]},
                     "region": region(box), "region_approx": True,
                     "text": {"lang": "la", "original": orig, "translation": tr, "commentary": note, "source": [team + " Box placed by eye."]}})
    for orig, tr, box in NAMES:
        anns.append({"id": f"m{len(anns) + 1:03d}", "view": "map", "category": "toponym", "tour": False, "confidence": "high",
                     "label": {"la": orig, "en": tr}, "region": region(box), "region_approx": True,
                     "text": {"lang": "la", "original": orig, "translation": tr, "commentary": NAME_NOTES.get(orig, ""),
                              "source": [team + " Box placed by eye."]}})
    texts = [("TARTARIA.", "TARTARY")] + list(zip(la, en))
    asrc = "Transcription and translation from the project file Prof. Caboara made with Claude and revised (“Atlas transcription”). Box placed by eye."
    for i, ((l, e), b) in enumerate(zip(texts, BACK_BOXES)):
        anns.append({"id": f"b{i:02d}", "view": "text", "category": "passage", "tour": True, "confidence": "high",
                     "label": {"en": BACK_LABELS[i]}, "region": region(b),
                     "text": {"lang": "la", "original": l, "translation": e, "commentary": "", "source": [asrc]}})
    out = {
        "_comment": "Generated by scripts/build_heyns.py from Prof. Caboara's transcription files. Boxes by eye, approximate.",
        "id": "heyns-1577",
        "title": {"la": "Tartariae sive magni Chami regni typus", "en": "Map of Tartary, or the Kingdom of the Great Khan"},
        "short": {"en": "Heyns, Tartary, 1577"},
        "creator": "Pieter Heyns, after Abraham Ortelius",
        "date": "Antwerp, 1595 (first edition 1577)",
        "notice": "The texts are Prof. Caboara's transcriptions and translations, made with an AI model (Claude) and revised by him. Only a selection of the names on the map is given. The boxes were placed by eye and are approximate.",
        "catalogue": {
            "repository": "Map: Bayerische Staatsbibliothek, Munich. Text page: from the PDF supplied by Prof. Caboara",
            "reference": "Reduced version of Ortelius's Tartaria (1570), from the pocket atlas begun by Pieter Heyns and Philips Galle (Spieghel der werelt, Antwerp, 1577). The Munich copy is p. 99 (signature O3) of the Antwerp edition of 1595, with Latin text",
            "extent": "Map, and the atlas text on Tartary",
            "digitised": f"Map {MAP_W:,} × {MAP_H:,} px (Munich); text page {TEXT_W:,} × {TEXT_H:,} px",
            "credit": "Map: Bayerische Staatsbibliothek München",
            "url": "https://www.digitale-sammlungen.de/en/view/bsb11165053?page=203",
        },
        "description": "\n".join([
            "A pocket-sized version of Ortelius's map of Tartary of 1570, engraved for the small atlas begun by Pieter Heyns in Antwerp in 1577 and shown here from the edition of 1595. It keeps Ortelius's title, his note on the fresh-water Scythian Ocean after Pliny and Marco Polo, and his note on Japan, with America across the Strait of Anian.",
            f"The {len(MAP_TEXTS) - 1} texts and {len(NAMES)} of the names can be read in the panel. Turn the page for the atlas's description of Tartary, in Latin and English: the Tartars' hordes and customs, after Herberstein, and Tangut, Cathay, Cambalu and Quinsai after Marco Polo, Niccolò de' Conti and Odoric.",
        ]),
        "categories": {"toponym": "Names", "inscription": "Note", "colophon": "Running head"},
        "views": [
            {"id": "map", "label": {"en": "Map"}, "tileSource": "tiles/heyns-1577-map.dzi", "width": MAP_W, "height": MAP_H},
            {"id": "text", "label": {"en": "Text"}, "tileSource": "tiles/heyns-1577-text.dzi", "width": TEXT_W, "height": TEXT_H},
        ],
        "annotations": anns,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(MAP_TEXTS)} texts, {len(NAMES)} names, {len(BACK_BOXES)} passages -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
