"""Build demo/data/yuan-jingshi-dadian.json, the basic annotation of the Yuan Jingshi dadian map.

    python scripts/build_yuan.py path/to/names.json

names.json is the table of the map's names made in Dec 2026 from Bretschneider's "Notices of the
Mediaeval Geography and History of Central and Western Asia" (1876), Oh Gilsun (2010) and
Kenzheakhmet (2022). This first annotation gives Bretschneider's reading of each name, with the
section and page of his book; the comparison of the three sources comes later.

The map shown is the 1844 Guweitang printing in the National Library of China, from Wikimedia
Commons. It is complete; Prof. Caboara's photographs, now the second view, lack nine names in a
strip of about three grid columns and in the fold. BOXES are in pixels of the 1844 image, fitted to
the characters on 24 Dec 2026 and checked by eye.
"""
import json
import sys
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent / "demo"
OUT = DEMO / "data" / "yuan-jingshi-dadian.json"
W, H = 3984, 2493

# id: (English label, (left, top, right, bottom))
BOXES = {
    1: ("Shazhou (Dunhuang)", (46, 1600, 105, 1732)),
    2: ("Tashbalik", (109, 1848, 190, 1939)),
    3: ("Kamul (Hami)", (190, 1849, 262, 1936)),
    4: ("Tibet", (830, 929, 896, 1014)),
    5: ("India", (1117, 508, 1188, 582)),
    6: ("Kashmir", (1337, 1094, 1420, 1181)),
    8: ("Country of the Uighurs", (327, 1844, 403, 1934)),
    9: ("Bishbalik", (403, 2012, 477, 2097)),
    10: ("Karakhodjo", (471, 1844, 546, 1935)),
    11: ("Lukchak (Lukchun)", (404, 1850, 475, 1932)),
    12: ("Toksun (?)", (330, 1931, 403, 2014)),
    13: ("Djambalik", (473, 2015, 543, 2095)),
    14: ("Khutukbai (Hutubi)", (543, 2011, 619, 2096)),
    15: ("Yankibalik", (615, 2011, 690, 2096)),
    16: ("Almalik", (968, 2008, 1051, 2091)),
    17: ("Country of the Karluks", (900, 2084, 976, 2170)),
    18: ("Pulad", (761, 2085, 830, 2177)),
    19: ("Emil (Imil)", (688, 2163, 761, 2247)),
    20: ("Ilibalik", (1044, 1926, 1123, 2012)),
    21: ("Yeyunchi (not identified)", (1119, 1925, 1196, 2009)),
    22: ("Kucha", (979, 1592, 1049, 1682)),
    23: ("Uch, or Ush", (1051, 1587, 1120, 1677)),
    24: ("Balimang (not identified)", (1044, 1680, 1124, 1760)),
    25: ("Khotan", (1120, 1505, 1191, 1598)),
    26: ("Yutian (Khotan)", (541, 1352, 613, 1439)),
    27: ("Kashgar", (1262, 1506, 1345, 1594)),
    28: ("The Turks", (1264, 1591, 1343, 1682)),
    29: ("Atbash", (1339, 1680, 1418, 1759)),
    30: ("East of the Pamirs", (1412, 1431, 1465, 1554)),
    31: ("Uzgend", (1495, 1594, 1561, 1677)),
    32: ("Kassan", (1565, 1673, 1640, 1755)),
    33: ("Babu (not identified)", (1566, 1597, 1638, 1674)),
    34: ("West of the Pamirs", (1506, 1339, 1569, 1492)),
    35: ("Marghinan", (1637, 1501, 1720, 1590)),
    36: ("Chach, or Tashkend", (1800, 1753, 1869, 1838)),
    37: ("Khodjend", (1805, 1498, 1873, 1588)),
    38: ("Samarkand", (2059, 1504, 2147, 1594)),
    39: ("Otrar", (2139, 1591, 2218, 1670)),
    40: ("Bukhara", (2218, 1424, 2296, 1503)),
    41: ("Nakhsheb (Karshi)", (2143, 1419, 2218, 1507)),
    42: ("Daran (?), in Khorazm", (2296, 1507, 2372, 1586)),
    43: ("Kath", (2379, 1591, 2445, 1667)),
    44: ("Tus", (1569, 1175, 1641, 1266)),
    45: ("Termez", (1911, 1261, 1993, 1349)),
    46: ("Badakhshan", (1565, 1004, 1644, 1096)),
    47: ("Kabul", (1572, 928, 1642, 1004)),
    48: ("Ghazna", (1640, 930, 1716, 1008)),
    50: ("Kipchak", (3500, 2234, 3569, 2304)),
    51: ("Russia", (3566, 2385, 3648, 2468)),
    52: ("Bulgar", (3049, 2384, 3135, 2457)),
    53: ("Solgat (?)", (3716, 2382, 3810, 2470)),
    54: ("Alans, or Ases", (3425, 2157, 3505, 2238)),
    55: ("Circassia", (3350, 2080, 3429, 2164)),
    56: ("Khorazm", (2445, 1676, 2529, 1754)),
    57: ("Sairam", (2226, 1671, 2290, 1761)),
    58: ("Barkhalighkend", (2214, 1840, 2290, 1919)),
    59: ("Djend (Jand)", (2223, 1925, 2284, 2004)),
    63: ("Bost", (1906, 853, 1988, 929)),
    65: ("Talecan", (2033, 1256, 2143, 1346)),
    66: ("Balkh", (1919, 1177, 1992, 1254)),
    70: ("Merv", (2218, 1261, 2300, 1344)),
    71: ("Dahistan", (2530, 1428, 2607, 1504)),
    72: ("Djurdjan", (2604, 1425, 2685, 1501)),
    73: ("Damghan (?)", (2679, 1347, 2764, 1427)),
    74: ("Simnan", (2685, 1252, 2754, 1351)),
    75: ("Sari", (2756, 1212, 2839, 1350)),
    76: ("Amol", (2838, 1175, 2909, 1345)),
    77: ("Khavar", (2761, 1090, 2836, 1214)),
    78: ("Dilem", (2839, 1086, 2907, 1171)),
    79: ("Alamut", (3056, 1169, 3140, 1255)),
    80: ("Lembesser", (2981, 1003, 3065, 1095)),
    81: ("Kazvin", (2911, 1171, 2987, 1257)),
    82: ("Sava", (2840, 1002, 2909, 1091)),
    83: ("Kashan", (2761, 1000, 2837, 1095)),
    84: ("Isfahan", (2836, 923, 2916, 1006)),
    85: ("Abhar", (3055, 1252, 3139, 1342)),
    86: ("Sultaniah", (2906, 1254, 2986, 1343)),
    87: ("Zendjan", (3139, 1252, 3211, 1337)),
    88: ("Derbend", (3133, 1670, 3215, 1748)),
    89: ("Bardaa", (3428, 1671, 3500, 1746)),
    90: ("Shirvan", (3214, 1001, 3291, 1088)),
    91: ("Takht-i Suleiman (?)", (3138, 1365, 3214, 1461)),
    92: ("Mosul", (3436, 1168, 3506, 1252)),
    93: ("Okbara", (3366, 920, 3438, 1000)),
    97: ("Kirmanshahan", (3059, 1000, 3143, 1092)),
    98: ("Nahavand", (2905, 1004, 2987, 1096)),
    99: ("Luristan", (3142, 1000, 3211, 1088)),
    100: ("Shulistan", (2760, 663, 2843, 756)),
    101: ("Shiraz", (2686, 666, 2764, 759)),
    102: ("Kazerun", (2844, 665, 2914, 757)),
    103: ("Kish", (3075, 331, 3147, 418)),
    104: ("Bahrain", (3227, 99, 3300, 174)),
    106: ("Constantinople", (3723, 1337, 3809, 1423)),
    107: ("Damietta (?)", (3722, 1430, 3808, 1494)),
    108: ("Egypt (Misr)", (3884, 406, 3946, 498)),
    109: ("Damascus", (3809, 835, 3885, 919)),
}
CAPTIONS = {  # id: (label, box, text on this print, translation)
    7: ("Lands of Du-lai T'ie-mu-r: the Chagatai khanate", (1724, 837, 1798, 1091), "篤來帖木兒所封地",
        "The land given in fief to Du-lai T'ie-mu-r, khan of the Chagatai realm."),
    49: ("Lands of Yue-dsu-bu (Uzbek): the Golden Horde", (3880, 1757, 3957, 2307), "月祖伯所封地即太祖長子朮赤之後",
         "The land given in fief to Yue-dsu-bu (Uzbek), a descendant of Jochi, eldest son of Taizu (Chinggis Khan)."),
    60: ("Lands of Bu-sa-yin (Abu Sa'id): Persia", (3301, 15, 3366, 592), "不賽因所封地即駙馬賽馬爾罕之祖",
         "The land given in fief to Bu-sa-yin (Abu Sa'id), the ancestor of the imperial son-in-law of Samarkand."),
}
# where this print differs from the form in the table
PRINT = {22: "若叉", 37: "忽毡", 58: "巴耳赤利", 59: "毡的", 70: "麻里九", 38: "散麻耳干", 47: "何不里", 52: "不思阿耳", 71: "的希思丹", 72: "米里章", 88: "達耳班", 89: "巴耳達阿",
         91: "撒里失", 92: "毛歹里", 97: "乞里沙杭", 106: "吉思荅你"}
READING = {28: "Turkey, that is the Turks", 44: "Thus (Tus), which the map wrongly places east of Balkh",
           52: "Bulgar, on the Volga; both copies of the map he used write 不思阿耳 by mistake for 不里阿耳",
           21: "\"impossible to identify\"; west of I-la-ba-li (Ilibalik)", 24: "\"I can make nothing of this name\"; north of Uch",
           91: "Takht-i Suleiman; he reads 撒里茫, from the Yuan History's list of places"}
CORNERS = [("南", "South", (101, 150, 189, 236)), ("西", "West", (3833, 107, 3949, 214)),
           ("東", "East", (76, 2341, 156, 2407)), ("北", "North", (3831, 2342, 3942, 2448))]
TOUR = [7, 17, 16, 20, 39, 57, 58, 59, 36, 38, 40, 56, 49, 50, 52, 60, 86, 108]
CITE = "Emil Bretschneider, Notices of the Mediaeval Geography and History of Central and Western Asia (1876), §{} (p. {})."
EYE = "Read on the 1844 printing (National Library of China)."


def region(b):
    return {"x": b[0], "y": b[1], "w": b[2] - b[0], "h": b[3] - b[1]}


def translation(n, x, label):
    """What the panel shows first: Bretschneider's reading and the place today."""
    out = [f"{label}. {'Not in Bretschneider.' if not x.get('bs') else 'Bretschneider: ' + (READING.get(n) or x['bid']).rstrip('.') + '.'}"]
    if x.get("mod") and not x["mod"].startswith("un"):
        country = f", {x['ctry']}" if x["kind"] == "place" and x.get("ctry") else ""
        out.append(f"{'Today' if x['kind'] == 'place' else 'Region'}: {x['mod']}{country}.")
    return "\n".join(out)


def commentary(x, shown):
    out = [f"In pinyin: {x['py']}."]
    if shown != x["zh"]:
        out.append(f"This print has {shown}; the form usually read is {x['zh']}.")
    return "\n".join(out)


def main(path):
    table = {int(x["id"][2:]): x for x in json.loads(Path(path).read_text(encoding="utf-8"))}
    anns = [{"id": "title", "view": "map", "category": "cartouche", "tour": True, "confidence": "high",
             "label": {"zh": "元經世大典地里圖", "en": "Title"}, "region": region((3381, 5, 3966, 95)),
             "text": {"lang": "zh", "original": "元經世大典地里圖",
                      "translation": "Geographical map of the Yuan Jingshi dadian (Compendium of Statecraft).",
                      "commentary": "The title is written from right to left. South is at the upper left, west at the upper right, east at the lower left and north at the lower right.",
                      "source": [EYE]}}]

    def add(n, category, label, shown, box, translation, zh=None):
        x = table[n]
        src = [CITE.format(x["bs"], x["bp"])] if x.get("bs") else (
              [f"Emil Bretschneider, Notices of the Mediaeval Geography and History of Central and Western Asia (1876), p. {x['bp']}."] if x.get("bp") else [])
        ann = {"id": x["id"].lower(), "view": "map", "category": category, "tour": n in TOUR,
               "confidence": "high" if category == "inscription" else x["conf"],
               "label": {"zh": zh or shown, "en": label}, "region": region(box)}
        ann["text"] = {"lang": "zh", "original": shown, "translation": translation,
                       "commentary": "" if category == "inscription" else commentary(x, shown),
                       "source": src + [EYE]}
        anns.append(ann)

    for n, (label, box, shown, tr) in CAPTIONS.items():
        add(n, "inscription", label, shown, box, tr, zh=table[n]["zh"])
    for n, (label, box) in BOXES.items():
        x = table[n]
        shown = PRINT.get(n, x["zh"])
        add(n, "region" if x["kind"] == "region" else "toponym", label, shown, box, translation(n, x, label))
    for zh, en, box in CORNERS:
        anns.append({"id": f"corner-{en.lower()}", "view": "map", "category": "cardinal", "tour": False, "confidence": "high",
                     "label": {"zh": zh, "en": en}, "region": region(box),
                     "text": {"lang": "zh", "original": zh, "translation": f"{en}.", "commentary": "", "source": [EYE]}})
    order = {a["id"]: i for i, a in enumerate(anns)}
    tour = ["title"] + [f"yj{n:03d}" for n in TOUR]  # the tour follows the order of the file
    anns.sort(key=lambda a: (tour.index(a["id"]) if a["id"] in tour else len(tour), order[a["id"]]))

    old = json.loads(OUT.read_text(encoding="utf-8"))
    out = {"_comment": "Generated by scripts/build_yuan.py. Main view: Wikimedia Commons, File:元经世大典地理图.png. Second view: the two page photographs Prof. Caboara sent, joined edge to edge.",
           "id": old["id"], "title": old["title"], "short": old["short"], "creator": old["creator"], "date": "c. 1330 (original); this print: Haiguo tuzhi, 1844",
           "notice": "A first, basic annotation after Emil Bretschneider (1876), prepared with an AI model (Claude) and not yet reviewed by a specialist. The large grey letters on the image are the library's watermark.",
           "catalogue": {
               "repository": "National Library of China, Beijing",
               "reference": old["catalogue"]["reference"].split(". Printed")[0] + ". Printed in 1844 (Daoguang 24) by Wei Yuan's Guweitang 古微堂",
               "extent": old["catalogue"]["extent"],
               "digitised": f"{W:,} × {H:,} px, from Wikimedia Commons (public domain). Second view: photographs of another copy, supplied by Prof. Marco Caboara, in which a strip of the map is missing",
               "credit": "National Library of China, via Wikimedia Commons",
               "url": "https://commons.wikimedia.org/wiki/File:%E5%85%83%E7%BB%8F%E4%B8%96%E5%A4%A7%E5%85%B8%E5%9C%B0%E7%90%86%E5%9B%BE.png"},
           "description": "\n".join([
               "A grid map of the Mongol lands west of China: the Chagatai khanate, the Ilkhanate of Persia and the Golden Horde. It comes from the Jingshi dadian 經世大典, the Yuan court's compendium of statecraft (completed 1331), and is shown here as reprinted in Wei Yuan's Haiguo tuzhi 海國圖志. Place names are written in the squares of the grid in Chinese transcription, such as 兀提剌耳 Otrar and 散麻耳干 Samarkand, and the corners are marked with the four directions, south at the upper left.",
               f"The {len(BOXES)} names and the titles of the three khanates can be read in the panel, with the identifications that Emil Bretschneider gave in 1876 in his Notices of the Mediaeval Geography and History of Central and Western Asia, and the modern place where one is known. Later studies differ on some of them."]),
           "categories": {"toponym": "Towns and places", "region": "Regions and peoples", "inscription": "Khanate", "cartouche": "Title",
                          "cardinal": "Direction"},
           "views": [
               {"id": "map", "label": {"en": "Map"}, "tileSource": "tiles/yuan-jingshi-dadian-1844.dzi", "width": W, "height": H},
               {"id": "photo", "label": {"en": "Photographs"}, "tileSource": "tiles/yuan-jingshi-dadian-map.dzi", "width": 3685, "height": 2500}], "annotations": anns}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(BOXES)} names, {len(CAPTIONS)} khanates -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
