"""Build demo/data/yuan-jingshi-dadian.json, the basic annotation of the Yuan Jingshi dadian map.

    python scripts/build_yuan.py path/to/names.json

names.json is the table of the map's names made in Dec 2026 from Bretschneider's "Notices of the
Mediaeval Geography and History of Central and Western Asia" (1876), Oh Gilsun (2010) and
Kenzheakhmet (2022). This first annotation gives Bretschneider's reading of each name, with the
section and page of his book; the comparison of the three sources comes later.

BOXES are in pixels of the joined image and were placed by eye on the characters on 23 Dec 2026.
HIDDEN are names of the map that this image lacks: about three columns of the grid are missing at
x = 2050 and one or two in the fold of the book at x = 1757. Their pins stand on the seam, in the
row of the grid that Oh gives; the row numbers are his.
"""
import json
import sys
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent / "demo"
OUT = DEMO / "data" / "yuan-jingshi-dadian.json"
SEAM, FOLD = 2050, 1757

# id: (English label, (left, top, right, bottom))
BOXES = {
    1: ("Shazhou (Dunhuang)", (78, 1560, 134, 1682)), 2: ("Tashbalik", (138, 1797, 211, 1878)),
    3: ("Kamul (Hami)", (212, 1797, 281, 1878)), 4: ("Tibet", (832, 919, 890, 998)),
    5: ("India", (1104, 532, 1172, 600)), 6: ("Kashmir", (1324, 1081, 1395, 1162)),
    8: ("Country of the Uighurs", (348, 1797, 413, 1877)), 9: ("Bishbalik", (420, 1959, 483, 2038)),
    10: ("Karakhodjo", (485, 1797, 552, 1878)), 11: ("Lukchak (Lukchun)", (420, 1797, 483, 1878)),
    12: ("Toksun (?)", (348, 1881, 413, 1954)), 13: ("Djambalik", (484, 1959, 551, 2038)),
    14: ("Khutukbai (Hutubi)", (553, 1959, 618, 2038)), 15: ("Yankibalik", (623, 1959, 690, 2038)),
    16: ("Almalik", (966, 1959, 1037, 2036)), 17: ("Country of the Karluks", (898, 2034, 966, 2110)),
    18: ("Pulad", (766, 2031, 824, 2117)), 19: ("Emil (Imil)", (688, 2112, 758, 2186)),
    20: ("Ilibalik", (1040, 1881, 1111, 1957)), 21: ("Yeyunchi (not identified)", (1112, 1881, 1181, 1955)),
    22: ("Kucha", (977, 1553, 1036, 1637)), 23: ("Uch, or Ush", (1043, 1553, 1108, 1633)),
    24: ("Balimang (not identified)", (1038, 1638, 1110, 1712)), 25: ("Khotan", (1114, 1472, 1174, 1559)),
    26: ("Yutian (Khotan)", (557, 1319, 618, 1396)), 27: ("Kashgar", (1252, 1472, 1323, 1554)),
    28: ("The Turks", (1252, 1555, 1323, 1636)), 29: ("Atbash", (1324, 1641, 1395, 1714)),
    30: ("East of the Pamirs", (1396, 1399, 1441, 1516)), 31: ("Uzgend", (1477, 1560, 1532, 1637)),
    32: ("Kassan", (1543, 1638, 1610, 1714)), 33: ("Babu (not identified)", (1546, 1561, 1607, 1637)),
    34: ("West of the Pamirs", (1483, 1319, 1542, 1458)), 35: ("Marghinan", (1615, 1472, 1686, 1555)),
    38: ("Samarkand", (1905, 1491, 1981, 1571)), 39: ("Otrar", (1983, 1574, 2050, 1643)),
    41: ("Nakhsheb (Karshi)", (1985, 1412, 2049, 1490)), 44: ("Tus", (1546, 1161, 1607, 1242)),
    45: ("Termez", (1764, 1263, 1834, 1341)), 46: ("Badakhshan", (1543, 1001, 1610, 1083)),
    47: ("Kabul", (1543, 925, 1610, 1000)), 48: ("Ghazna", (1611, 925, 1684, 1002)),
    50: ("Kipchak", (3036, 2206, 3094, 2275)), 51: ("Russia", (3089, 2347, 3159, 2420)),
    52: ("Bulgar", (2603, 2340, 2677, 2404)), 53: ("Solgat (?)", (3230, 2345, 3312, 2423)),
    54: ("Alans, or Ases", (2962, 2133, 3034, 2204)), 55: ("Circassia", (2898, 2053, 2965, 2131)),
    56: ("Khorazm", (2055, 1656, 2127, 1728)), 63: ("Bost", (1762, 872, 1832, 947)),
    65: ("Talecan", (1880, 1256, 1977, 1340)), 66: ("Balkh", (1764, 1188, 1834, 1255)),
    71: ("Dahistan", (2141, 1417, 2207, 1492)), 72: ("Djurdjan", (2212, 1417, 2281, 1492)),
    73: ("Damghan (?)", (2285, 1350, 2358, 1420)), 74: ("Simnan", (2293, 1262, 2351, 1350)),
    75: ("Sari", (2362, 1225, 2433, 1350)), 76: ("Amol", (2440, 1193, 2500, 1348)),
    77: ("Khavar", (2368, 1112, 2435, 1224)), 78: ("Dilem", (2443, 1110, 2503, 1185)),
    79: ("Alamut", (2648, 1192, 2720, 1268)), 80: ("Lembesser", (2580, 1033, 2652, 1115)),
    81: ("Kazvin", (2509, 1192, 2574, 1268)), 82: ("Sava", (2447, 1030, 2505, 1109)),
    83: ("Kashan", (2370, 1027, 2438, 1111)), 84: ("Isfahan", (2445, 955, 2513, 1028)),
    85: ("Abhar", (2645, 1269, 2717, 1349)), 86: ("Sultaniah", (2504, 1269, 2572, 1348)),
    87: ("Zendjan", (2723, 1265, 2784, 1350)), 88: ("Derbend", (2707, 1663, 2777, 1735)),
    89: ("Bardaa", (2983, 1665, 3047, 1739)), 90: ("Shirvan", (2800, 1038, 2869, 1115)),
    91: ("Takht-i Suleiman (?)", (2718, 1380, 2786, 1465)), 92: ("Mosul", (3003, 1200, 3070, 1274)),
    93: ("Okbara", (2944, 965, 3013, 1035)), 97: ("Kirmanshahan", (2655, 1033, 2727, 1115)),
    98: ("Nahavand", (2509, 1033, 2579, 1115)), 99: ("Luristan", (2734, 1033, 2792, 1111)),
    100: ("Shulistan", (2378, 705, 2449, 788)), 101: ("Shiraz", (2305, 705, 2375, 788)),
    102: ("Kazerun", (2452, 708, 2519, 790)), 103: ("Kish", (2688, 388, 2749, 469)),
    104: ("Bahrain", (2834, 168, 2900, 232)), 106: ("Constantinople", (3273, 1363, 3347, 1439)),
    107: ("Damietta (?)", (3270, 1447, 3344, 1502)), 108: ("Egypt (Misr)", (3453, 476, 3522, 565)),
    109: ("Damascus", (3370, 891, 3435, 965)),
}
CAPTIONS = {  # id: (label, box, text on this print, translation)
    7: ("Lands of Du-lai T'ie-mu-r: the Chagatai khanate", (1693, 846, 1759, 1080), "篤來帖木兒所封地",
        "The land given in fief to Du-lai T'ie-mu-r, khan of the Chagatai realm."),
    49: ("Lands of Yue-dsu-bu (Uzbek): the Golden Horde", (3395, 1762, 3469, 2285), "月祖伯所封地即太祖長子朮赤之後",
         "The land given in fief to Yue-dsu-bu (Uzbek), a descendant of Jochi, eldest son of Taizu (Chinggis Khan)."),
    60: ("Lands of Bu-sa-yin (Abu Sa'id): Persia", (2890, 88, 2968, 646), "不賽因所封地即駙馬賽馬爾罕之祖",
         "The land given in fief to Bu-sa-yin (Abu Sa'id), the ancestor of the imperial son-in-law of Samarkand."),
}
HIDDEN = {  # id: (label, x, row of the grid)
    70: ("Merv", SEAM, 16), 40: ("Bukhara", SEAM, 18), 42: ("Daran (?), in Khorazm", SEAM, 19), 43: ("Kath", SEAM, 20),
    57: ("Sairam", SEAM, 21), 58: ("Barkhalighkend", SEAM, 23), 59: ("Djend (Jand)", SEAM, 24),
    37: ("Khodjend", FOLD, 19), 36: ("Chach, or Tashkend", FOLD, 22),
}
# where this print differs from the form in the table
PRINT = {22: "若叉", 38: "散麻耳干", 47: "何不里", 52: "不思阿耳", 71: "的希思丹", 72: "米里章", 88: "達耳班", 89: "巴耳達阿",
         91: "撒里失", 92: "毛歹里", 97: "乞里沙杭", 106: "吉思荅你"}
READING = {28: "Turkey, that is the Turks", 44: "Thus (Tus), which the map wrongly places east of Balkh",
           52: "Bulgar, on the Volga; both copies of the map he used write 不思阿耳 by mistake for 不里阿耳",
           21: "\"impossible to identify\"; west of I-la-ba-li (Ilibalik)", 24: "\"I can make nothing of this name\"; north of Uch",
           91: "Takht-i Suleiman; he reads 撒里茫, from the Yuan History's list of places"}
CORNERS = [("南", "South", (148, 178, 224, 264)), ("西", "West", (3420, 191, 3522, 287)),
           ("東", "East", (85, 2262, 162, 2326)), ("北", "North", (3339, 2312, 3437, 2407))]
TOUR = [7, 17, 16, 20, 39, 57, 58, 59, 36, 38, 40, 56, 49, 50, 52, 60, 86, 108]
CITE = "Emil Bretschneider, Notices of the Mediaeval Geography and History of Central and Western Asia (1876), §{} (p. {})."
EYE = "Box placed by eye."


def region(b):
    return {"x": b[0], "y": b[1], "w": b[2] - b[0], "h": b[3] - b[1]}


def row_y(r):
    return round(2 * (45 + (r - 0.5) * 39.2))


def translation(n, x, label, hidden):
    """What the panel shows first: Bretschneider's reading and the place today."""
    out = [f"{label}. {'Not in Bretschneider.' if not x.get('bs') else 'Bretschneider: ' + (READING.get(n) or x['bid']).rstrip('.') + '.'}"]
    if x.get("mod") and not x["mod"].startswith("un"):
        country = f", {x['ctry']}" if x["kind"] == "place" and x.get("ctry") else ""
        out.append(f"{'Today' if x['kind'] == 'place' else 'Region'}: {x['mod']}{country}.")
    if hidden:
        out.append("The characters cannot be seen here: the strip of the map that carries them is missing from this image. The pin marks where it belongs.")
    return "\n".join(out)


def commentary(x, shown):
    out = [f"In pinyin: {x['py']}."]
    if shown != x["zh"]:
        out.append(f"This print has {shown}; the form usually read is {x['zh']}.")
    return "\n".join(out)


def main(path):
    table = {int(x["id"][2:]): x for x in json.loads(Path(path).read_text(encoding="utf-8"))}
    anns = [{"id": "title", "view": "map", "category": "cartouche", "tour": True, "confidence": "high",
             "label": {"zh": "元經世大典地里圖", "en": "Title"}, "region": region((2995, 91, 3540, 171)),
             "text": {"lang": "zh", "original": "元經世大典地里圖",
                      "translation": "Geographical map of the Yuan Jingshi dadian (Compendium of Statecraft).",
                      "commentary": "The title is written from right to left. South is at the upper left, west at the upper right, east at the lower left and north at the lower right.",
                      "source": [EYE]}}]

    def add(n, category, label, shown, box, translation, hidden=False, zh=None):
        x = table[n]
        src = [CITE.format(x["bs"], x["bp"])] if x.get("bs") else (
              [f"Emil Bretschneider, Notices of the Mediaeval Geography and History of Central and Western Asia (1876), p. {x['bp']}."] if x.get("bp") else [])
        ann = {"id": x["id"].lower(), "view": "map", "category": category, "tour": n in TOUR,
               "confidence": "high" if category == "inscription" else x["conf"],
               "label": {"zh": zh or shown, "en": label}, "region": region(box)}
        if hidden:
            ann["region_approx"] = True
        ann["text"] = {"lang": "zh", "original": shown, "translation": translation,
                       "commentary": "" if category == "inscription" else commentary(x, shown),
                       "source": src + ["Position from the grid in Oh Gilsun (2010)." if hidden else EYE]}
        anns.append(ann)

    for n, (label, box, shown, tr) in CAPTIONS.items():
        add(n, "inscription", label, shown, box, tr, zh=table[n]["zh"])
    for n, (label, box) in BOXES.items():
        x = table[n]
        shown = PRINT.get(n, x["zh"])
        add(n, "region" if x["kind"] == "region" else "toponym", label, shown, box, translation(n, x, label, False))
    for n, (label, cx, r) in HIDDEN.items():
        y = row_y(r)
        add(n, "hidden", label, table[n]["zh"], (cx - 20, y - 20, cx + 20, y + 20), translation(n, table[n], label, True), hidden=True)
    for zh, en, box in CORNERS:
        anns.append({"id": f"corner-{en.lower()}", "view": "map", "category": "cardinal", "tour": False, "confidence": "high",
                     "label": {"zh": zh, "en": en}, "region": region(box),
                     "text": {"lang": "zh", "original": zh, "translation": f"{en}.", "commentary": "", "source": [EYE]}})
    order = {a["id"]: i for i, a in enumerate(anns)}
    tour = ["title"] + [f"yj{n:03d}" for n in TOUR]  # the tour follows the order of the file
    anns.sort(key=lambda a: (tour.index(a["id"]) if a["id"] in tour else len(tour), order[a["id"]]))

    old = json.loads(OUT.read_text(encoding="utf-8"))
    out = {"_comment": "Generated by scripts/build_yuan.py. The image joins the two page photographs Prof. Caboara sent (Mongol Map A.tif, right half; Mongol Map B.tif, left half), edge to edge.",
           "id": old["id"], "title": old["title"], "short": old["short"], "creator": old["creator"], "date": old["date"],
           "notice": f"A first, basic annotation after Emil Bretschneider (1876), prepared with an AI model (Claude) and not yet reviewed by a specialist. The two pages of the book were photographed separately and joined here. Some columns of the grid are missing from the image, and with them {len(HIDDEN)} names, among them Bukhara, Sairam and Tashkent; pins mark where they belong.",
           "catalogue": old["catalogue"],
           "description": "\n".join([
               "A grid map of the Mongol lands west of China: the Chagatai khanate, the Ilkhanate of Persia and the Golden Horde. It comes from the Jingshi dadian 經世大典, the Yuan court's compendium of statecraft (completed 1331), and is shown here as reprinted in Wei Yuan's Haiguo tuzhi 海國圖志. Place names are written in the squares of the grid in Chinese transcription, such as 兀提剌耳 Otrar and 散麻耳干 Samarkand, and the corners are marked with the four directions, south at the upper left.",
               f"The {len(BOXES) + len(HIDDEN)} names and the titles of the three khanates can be read in the panel, with the identifications that Emil Bretschneider gave in 1876 in his Notices of the Mediaeval Geography and History of Central and Western Asia, and the modern place where one is known. Later studies differ on some of them."]),
           "categories": {"toponym": "Towns and places", "region": "Regions and peoples", "inscription": "Khanate", "cartouche": "Title",
                          "cardinal": "Direction", "hidden": "Missing from this image"},
           "views": old["views"], "annotations": anns}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(BOXES)} names, {len(HIDDEN)} missing from the image, {len(CAPTIONS)} khanates -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
