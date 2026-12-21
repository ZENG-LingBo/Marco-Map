"""Build demo/data/jenkinson-1562.json, the reading edition of Anthony Jenkinson's map of Russia,
Muscovy and Tartary (London, 1562), in the Wrocław copy (map 160 of the collection).

    python scripts/build_jenkinson.py ../maps-dec21/jenkinson-1562/jenkinson-1562-texts.md

Prof. Caboara asked on 8 Dec 2026 for the texts of this map, and on 21 Dec 2026 for its annotation
to go on. The texts file holds the 29 inscriptions, read from the scan and translated by an AI
model (Claude) on 9 Dec 2026, cross-checked with Ortelius's copy of the map (1570, already on the site)
and checked again on the scan on 21 Dec 2026. The rulers' labels, the compass words, the scale,
the privilege and the names below were read by an AI model (Claude) on 21 Dec 2026 from twenty crops of
the full image at half size, with pixel rulers to place each box (maps-dec21/crops/); each box was then
checked on a contact sheet of 700 px windows with a 100 px grid and moved onto its text
(maps-dec21/sheets/fixes.txt). Readings of
names in the Ortelius edition were used as a reference. Boxes are placed by eye and approximate.
Giant spaced names (SAMOYEDA, TARTARIA, PERSIA) are boxed across all their letters.
"""
import json
import re
import sys
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent / "demo"
ID = "jenkinson-1562"
OUT = DEMO / "data" / f"{ID}.json"
MAP_W, MAP_H = 15000, 11415
MAP_TILES = "https://tiles.mappingtartary.com/1562-Jenkinson_Wroclaw_9590_IV_C_117_0001-view.dzi"
READ = "Read by an AI model (Claude) from the Wrocław scan"

# Section number -> (category, short label). Everything else in the texts file is a note.
SECTIONS = {1: ("cartouche", "Title"), 3: ("cartouche", "Titles of Ivan IV"),
            17: ("cartouche", "Dedication to Sir Henry Sidney"), 18: ("inscription", "Turkmens")}
# The Turkmen text is engraved in two narrow red frames side by side.
TURKMEN_BOXES = [(7330, 7480, 7600, 8420), (7610, 7480, 7890, 8420)]

# (original, translation, box, note)
RULERS = [
    ("AZIM CHAN", "Azim Khan", (9170, 7210, 9410, 7320), "Enthroned among the Turkmens; the note beside him says Azim Khan holds first place among five brothers who share the Turkmen realm."),
    ("ISMAEL SOPHI", "Ismail the Sophy, king of Persia", (5130, 9730, 5370, 9860), "The shah of Persia, called the Sophy after the Safavid dynasty, named after its founder Ismail I."),
    ("BLAG CHAN", "Blag Khan", (10411, 8051, 10581, 8181), ""),
    ("MAHVMET CHAN", "Mahumet Khan", (10979, 7906, 11189, 8040), "Enthroned at Samarkand (Shamarghan)."),
    ("APHIS CHAN", "Aphis Khan", (11712, 7622, 11892, 7742), ""),
    ("ALIE CHAN", "Alie Khan", (13050, 9291, 13220, 9411), "Enthroned among the Kirghiz."),
    ("KVRCOT CHAN", "Kurcot Khan", (11525, 10160, 11755, 10284), ""),
]
SMALL = [
    ("colophon", "Privilege", "Cum Serenissimae Reginae privilegio", "With the privilege of the Most Serene Queen", (9960, 9890, 10510, 10140), "The queen is Elizabeth I."),
    ("diagram", "Scale of miles", "Scala miliarium. Russica milia, Anglica, Hispanica",
     "Scale of miles: Russian, English and Spanish", (8080, 9900, 9800, 10420),
     "Three scales one above the other: Russian miles to 400, English to 300, Spanish to 100, with a pair of dividers above."),
    ("cardinal", "North", "SEPTENTRIO", "North", (7380, 450, 7750, 520), ""),
    ("cardinal", "East", "ORIENS", "East", (13950, 5560, 14250, 5680), ""),
    ("cardinal", "South", "MERIDIES", "South", (7480, 10950, 7820, 11020), ""),
    ("cardinal", "West", "OCCIDENS", "West", (860, 5750, 1190, 5830), ""),
    ("illustration", "Arms of Sir Henry Sidney", "The arms of Sir Henry Sidney, the map's dedicatee, with the Sidney crest, a porcupine.", "The arms of Sir Henry Sidney, the map's dedicatee, with the Sidney crest, a porcupine.",
     (2400, 9450, 4100, 10750), "Below the dedication. The pheon (arrowhead) in the shield is the Sidney charge."),
]
# Peoples, regions and seas, mostly in large spaced capitals.
REGIONS = [
    ("MARE SEPTENTRIONALE", "The Northern Sea", (4100, 770, 7110, 900), ""),
    ("LAPPIA", "Lappia [Lapland]", (3790, 1480, 4000, 1900), "Spaced down the coast: LAP / PI / A."),
    ("OBDORA", "Obdora", (6380, 1150, 7150, 2560), "Spaced: OB / DO / RA."),
    ("IOVGHORIA", "Iovghoria [Yugra]", (7280, 1130, 7820, 2260), "Spaced: IOV / GHO / RIA."),
    ("CONDORA", "Condora [the Konda country]", (5200, 1830, 6200, 2050), "Spaced: C O N / D O R A."),
    ("SAMOYEDA", "Samoyeda [the land of the Samoyeds]", (4900, 1800, 13450, 2520), "Spaced right across the north of the map: S, A, M, O, Y, E, D, A."),
    ("MOLGOMZAIA", "Molgomzaia", (9670, 1270, 10720, 1380), ""),
    ("BAIDA", "Baida", (11050, 1500, 11600, 1620), ""),
    ("COLMACK", "Colmack [Kalmyks]", (12320, 1580, 13470, 1720), ""),
    ("DVINA", "Dvina [the Northern Dvina country]", (4100, 2480, 5300, 3100), "Spaced: D / V / I / N / A."),
    ("MESCHORA", "Meschora", (4000, 2700, 4540, 2960), "Spaced: MES CHO / RA."),
    ("CARGAPOLIA", "Cargapolia [the Kargopol country]", (3400, 2950, 4250, 3100), ""),
    ("PERMIA", "Permia [Perm]", (5600, 2950, 6450, 3390), "Spaced: P E R / M I A."),
    ("VSTIVG", "Vstivg [the Ustyug country]", (4640, 3220, 5450, 3940), "Spaced: V S / S T I / V G; the large S may belong to it or to RVSSIA."),
    ("TVMEN", "Tumen [Tyumen]", (7080, 3130, 9000, 3310), "Spaced: T V M E N."),
    ("KITAIA LACVS", "Lake Kitaia", (9720, 3000, 10420, 3420), ""),
    ("LIVONIA", "Livonia", (1580, 3780, 2170, 4800), "Spaced: LI / VO / NIA."),
    ("NOVOGARDIA", "Novogardia [the Novgorod country]", (2850, 3720, 3650, 4410), "Spaced: NOVO / GAR / DIA."),
    ("VOLOGDA", "Vologda", (3600, 3340, 4300, 3570), "Spaced: VO / LOG DA."),
    ("CEREMISE LOWGOVOI", "Ceremise Lowgovoi [the Meadow Cheremis]", (4980, 3790, 5800, 4310), "Spaced: CERE / MISE / LOWGOVOI."),
    ("VACHIN", "Vachin", (5750, 3719, 6280, 3829), ""),
    ("CAZANE", "Cazane [Kazan]", (5683, 4014, 5983, 4484), "Spaced: CA / ZA / NE."),
    ("VOLODEMER", "Volodemer [Vladimir]", (4021, 4274, 4491, 4794), "Spaced: VO / LO DE / MER."),
    ("MOSCOVIA", "Moscovia [Muscovy]", (3380, 4140, 3880, 5320), "Spaced around Moscow: M / O S / CO / VI / A. [?] for the grouping of the letters."),
    ("CEREMISE GORNI", "Ceremise Gorni [the Hill Cheremis]", (5510, 4710, 5950, 5310), "Spaced: CERE / MISE / GOR / NI."),
    ("REZANE", "Rezane [Ryazan]", (3962, 5009, 4372, 5269), "Spaced diagonally: R E Z A …"),
    ("CASSACKIA", "Cassackia [the Kazakh country]", (10450, 3900, 12250, 6380), "Spaced in three rows: C A S / S A C / K I A."),
    ("LITVANIA", "Litvania [Lithuania]", (1580, 5450, 2120, 6010), "Spaced: LITV / ANIA."),
    ("MORDVA", "Mordva [the Mordvins]", (4320, 5480, 5250, 5620), "Spaced: MOR … DVA."),
    ("NAGAIA", "Nagaia [the Nogai country]", (6100, 5550, 9750, 5760), "Spaced along the top of the steppe: N A G A I A. [?] for the I."),
    ("TARTARIA", "Tartaria [Tartary]", (4600, 5700, 12000, 6050), "Spaced right across the middle of the map: T, A, R, T, A … [?] for the end of the word, which is lost among the drawings."),
    ("CRIMEA", "Crimea", (3610, 5900, 3990, 5980), ""),
    ("CHIRKASSI", "Chirkassi [Circassians]", (4100, 6900, 4600, 6990), ""),
    ("PETIGORSKI", "Petigorski [the Circassians of Pyatigorsk]", (4280, 7140, 5070, 7230), ""),
    ("ASTRACAN", "Astracan [Astrakhan]", (5190, 6490, 5560, 7330), "Spaced: AS / TRA / CAN."),
    ("TVRKMEN", "Turkmen [the Turkmens]", (8800, 6950, 10450, 7750), "Spaced: T, V R K, I, M E N. The large I between K and MEN is read with the name. [?]"),
    ("SHAMARGHAN", "Shamarghan [Samarkand]", (10770, 7520, 11960, 8810), "Spaced: S H A / M A R / G H A N."),
    ("BOGHAR", "Boghar [Bukhara]", (9980, 7700, 10990, 9110), "Spaced: B O / G H A R."),
    ("TASKENT", "Taskent [Tashkent]", (11400, 7520, 13300, 8960), "Spaced: T A S / K E N T."),
    ("KIRGES", "Kirges [Kyrgyz]", (13240, 9040, 13600, 9710), "Spaced: KIR / GES."),
    ("MHOGHOL", "Mhoghol [the Moghuls]", (11910, 10400, 12740, 10510), ""),
    ("MARE CASPIVM", "The Caspian Sea", (5580, 8040, 6600, 8180), ""),
    ("MEDIA", "Media", (5900, 9150, 8260, 9340), "Spaced: E / D / I / A; the M is not visible on this copy. [?]"),
    ("PERSIA", "Persia", (4800, 10420, 10050, 10620), "Spaced along the bottom of the map: P E R S I A."),
    ("Palus Meotis", "Palus Maeotis [Sea of Azov]", (3150, 6950, 3550, 7030), ""),
    ("Sinus Finlandicus", "The Finnish Gulf [Gulf of Finland]", (1530, 2980, 1680, 3600), "Written down the coast: Si / nus / Finla / dicus."),
    ("HORDA", "Horde", (11140, 5199, 11320, 5247), "One of several HORDA labels among the tents of the steppe."),
    ("ritus quidam Kirgessorum", "A rite of the Kirghiz", (11610, 7146, 11890, 7256), "Under the tree of the Kirghiz rite; see the note on the Kirghiz."),
    ("Maxouii Scythae [?]", "Maxouii Scythians [?]", (6472, 6846, 6764, 6912), "Reading uncertain."),
    ("montes Paraponisi", "Paraponisi mountains [Paropamisus, the Hindu Kush]", (10830, 10440, 11220, 10500), ""),
    ("Orbis Zona", "The Girdle of the World [the Ural Mountains]", (6654, 2096, 6834, 2396), "Written along the range: Orbis / Zona."),
]
# Towns, rivers, lakes, capes and islands.
PLACES = [
    ("Doms hoff", "Doms hoff", (3452, 701, 3612, 761), ""),
    ("Wardhows", "Wardhows [Vardø]", (3730, 681, 3920, 735), ""),
    ("Khegore", "Khegore", (3770, 786, 3910, 834), ""),
    ("S. Maria nes.", "St Mary's ness", (3883, 866, 4083, 924), ""),
    ("Kildina ostroua", "Kildin islands", (3971, 916, 4251, 974), ""),
    ("C. Sowerbere", "Cape Sowerbere", (4054, 986, 4254, 1044), ""),
    ("In. sti Petri", "Island of St Peter", (4112, 1066, 4282, 1114), ""),
    ("Kola fl.", "Kola river", (3790, 991, 3900, 1039), ""),
    ("Insulae sti Georgii", "Islands of St George", (3690, 1170, 3950, 1238), ""),
    ("C. confort", "Cape Comfort", (3858, 1305, 4048, 1363), ""),
    ("Arzeua fl.", "Arzeua river", (4101, 1285, 4271, 1343), ""),
    ("Ins. sti Ihoannis", "Island of St John", (4074, 1334, 4254, 1408), ""),
    ("Iuana creost", "Iuana creost", (4367, 1225, 4577, 1283), ""),
    ("C. gallant", "Cape Gallant", (4440, 1410, 4600, 1470), ""),
    ("Lombosshock", "Lombosshock", (4180, 1440, 4370, 1500), ""),
    ("Corpus Xpi P.", "Corpus Christi Point", (4220, 1540, 4450, 1600), ""),
    ("baia sti Albani", "Bay of St Albans", (4220, 1590, 4430, 1650), ""),
    ("C. race", "Cape Race", (4360, 1640, 4460, 1690), ""),
    ("tree ostroui", "Tre ostroui [three islands]", (4350, 1670, 4520, 1720), ""),
    ("C. gratia", "Cape of Grace", (4370, 1710, 4500, 1760), ""),
    ("Poulogue N.", "Poulogue N.", (4180, 1650, 4350, 1800), "Written at a slant."),
    ("C. S. Ihoannis", "Cape of St John", (4800, 1690, 5030, 1750), ""),
    ("Morzouets", "Morzouets", (4650, 1720, 4850, 1780), "One of two places of this name on the White Sea."),
    ("C. bone fortune", "Cape of Good Fortune", (4514, 1861, 4704, 1961), ""),
    ("P. penticost", "Pentecost Point", (4482, 1967, 4692, 2035), ""),
    ("Zolotitsa", "Zolotitsa", (4465, 2017, 4605, 2075), ""),
    ("Fox noz", "Fox nose", (4380, 2081, 4506, 2131), ""),
    ("Posda", "Posda [?]", (4403, 2126, 4487, 2174), ""),
    ("Koskanoz", "Koskanoz", (4246, 2166, 4406, 2214), ""),
    ("Sugha mora", "Sugha mora", (4459, 2171, 4639, 2229), ""),
    ("Solofki", "Solofki [Solovki]", (4042, 2096, 4172, 2144), ""),
    ("Varziga fl.", "Varziga river", (3810, 1860, 3960, 1920), ""),
    ("Onega fl.", "Onega river", (3810, 2200, 3900, 2380), "Written along the river."),
    ("Owna", "Owna", (4067, 2290, 4163, 2338), ""),
    ("S. Michael", "St Michael", (4450, 2320, 4620, 2380), "The monastery of the Archangel Michael, later Arkhangelsk."),
    ("S. Nicolas", "St Nicholas", (4304, 2330, 4454, 2398), "The English landing place on the Dvina, at the monastery of St Nicholas."),
    ("Colmogro", "Colmogro [Kholmogory]", (4432, 2510, 4572, 2568), ""),
    ("Pinigo", "Pinega", (4665, 2475, 4755, 2523), ""),
    ("Yemsa", "Yemsa", (4635, 2488, 4735, 2568), ""),
    ("Caminoz", "Caminoz", (4920, 1220, 5100, 1290), ""),
    ("Morzouets", "Morzouets", (5200, 1290, 5380, 1350), ""),
    ("Sloboda", "Sloboda", (5030, 2100, 5180, 2170), ""),
    ("Lampas", "Lampas", (4980, 2170, 5120, 2230), ""),
    ("Kowloai", "Kowloai", (4960, 2254, 5100, 2302), ""),
    ("Mezena fl.", "Mezena river [Mezen]", (5190, 2141, 5450, 2241), ""),
    ("Micola", "Micola", (4898, 2410, 5008, 2462), ""),
    ("Toima fl.", "Toima river", (4781, 2796, 4941, 2910), ""),
    ("Duina fl.", "Duina river [Northern Dvina]", (4740, 2900, 4870, 3080), ""),
    ("Shenkoria", "Shenkoria", (4570, 3000, 4720, 3060), ""),
    ("Cargapowl", "Cargapowl [Kargopol]", (4290, 3105, 4490, 3161), ""),
    ("Noua Zemla", "Nova Zemla [Novaya Zemlya]", (6100, 640, 6330, 710), ""),
    ("Vaigats", "Vaigats [Vaygach Island]", (6350, 970, 6450, 1020), ""),
    ("Colgoyeue", "Colgoyeue [Kolguyev]", (5650, 1060, 5830, 1120), ""),
    ("Pechora", "Pechora", (5925, 1416, 6043, 1464), ""),
    ("Pechora fl.", "Pechora river", (6200, 1450, 6300, 1800), "Written along the river."),
    ("Pustezora", "Pustezora [Pustozersk]", (6491, 1926, 6649, 1974), ""),
    ("Oba fl.", "Oba river [Ob]", (7020, 1000, 7150, 1150), "Written along the river, near its mouth."),
    ("Oba fl.", "Oba river [Ob]", (8034, 2560, 8162, 2608), ""),
    ("Siber", "Siber [Sibir]", (8212, 2860, 8290, 2908), ""),
    ("Perme velik", "Perme velik [Great Perm]", (6060, 3160, 6290, 3220), ""),
    ("Voichogda fl.", "Voichogda river [Vychegda]", (5050, 3120, 5250, 3230), "Written along the river."),
    ("Voichogda fl.", "Voichogda river [Vychegda]", (5640, 3170, 5820, 3230), ""),
    ("Yama", "Yama", (1721, 3144, 1819, 3192), ""),
    ("Volgha fl.", "Volgha river [Volkhov]", (1819, 3014, 1967, 3122), ""),
    ("Ourshock lacus", "Ourshock lake", (2200, 3110, 2420, 3170), ""),
    ("Onega fl.", "Onega river", (3050, 3240, 3150, 3300), ""),
    ("Vladiskoy lacus", "Vladiskoy lake", (2620, 3410, 2800, 3470), ""),
    ("Iuan gorode", "Iuan gorode [Ivangorod]", (1810, 3560, 2000, 3620), ""),
    ("Rougodiue vel Narue", "Rougodive or Narva", (1556, 3657, 1816, 3785), ""),
    ("Velica fl.", "Velika river", (1880, 3640, 2030, 3720), ""),
    ("Kebela", "Kebela", (2142, 3912, 2290, 3970), ""),
    ("Pskoue", "Pskoue [Pskov]", (2235, 4052, 2383, 4110), ""),
    ("Nouogorod Velica", "Novgorod the Great [Veliky Novgorod]", (2628, 4092, 2786, 4210), ""),
    ("Volotchock", "Volotchock [Vyshny Volochyok]", (2861, 4062, 3069, 4120), ""),
    ("Vysta fl.", "Vysta river", (2990, 3915, 3110, 4055), ""),
    ("Borkhoue", "Borkhoue", (2479, 4266, 2657, 4334), ""),
    ("Louke", "Louke [Velikiye Luki]", (2852, 4236, 2970, 4294), ""),
    ("Vstiug zelesna", "Vstiug zelesna [Ustyuzhna Zheleznopolskaya]", (3444, 3804, 3688, 3864), ""),
    ("Mologha fl.", "Mologha river", (3518, 3916, 3676, 3994), ""),
    ("Kholopia", "Kholopia", (3606, 4056, 3754, 4104), ""),
    ("Ouglets", "Ouglets [Uglich]", (3581, 4220, 3709, 4268), ""),
    ("Cashim", "Cashim [Kashin]", (3464, 4335, 3582, 4393), ""),
    ("Yearaslaue", "Yearaslaue [Yaroslavl]", (3927, 4170, 4065, 4288), ""),
    ("Rostoue", "Rostoue [Rostov]", (3930, 4365, 4048, 4413), ""),
    ("Perasslaue", "Perasslaue [Pereslavl-Zalessky]", (3878, 4500, 4036, 4558), ""),
    ("Troitskoy", "Troitskoy [the Trinity monastery]", (3870, 4570, 4010, 4630), ""),
    ("Vologda", "Vologda", (4036, 3894, 4174, 3952), ""),
    ("Vologda fl.", "Vologda river", (3880, 3780, 4040, 3840), ""),
    ("Biatla ozera", "Biatla lake", (3540, 3390, 3620, 3460), ""),
    ("Castrome", "Castrome [Kostroma]", (4155, 4104, 4293, 4162), ""),
    ("Voronets", "Voronets", (2430, 4440, 2560, 4500), ""),
    ("Owpocki", "Owpocki", (2140, 4500, 2270, 4560), ""),
    ("Volga, Rha uel Edel fl.", "Volga, Rha or Edel river [Volga]", (2730, 4500, 3010, 4700), "Written along the river near its source."),
    ("Volock lacus", "Volock lake", (2500, 4620, 2600, 4760), ""),
    ("Torshock", "Torshock [Torzhok]", (3192, 4562, 3340, 4620), ""),
    ("Goradine", "Goradine", (3525, 4532, 3663, 4590), ""),
    ("Tuer", "Tuer [Tver]", (3520, 4660, 3600, 4720), ""),
    ("Duina fl.", "Duina river [Western Dvina]", (1571, 4802, 1739, 4860), ""),
    ("Widepsky", "Widepsky [Vitebsk]", (1851, 4851, 2079, 4919), ""),
    ("Boristhine fl.", "Boristhenes river [Dnieper]", (2630, 4870, 2740, 5050), "Written along the river."),
    ("Mosko fl.", "Mosko river [Moskva]", (3532, 4886, 3630, 4984), ""),
    ("Moskua", "Moskua [Moscow]", (3780, 4916, 3898, 4984), ""),
    ("Mozaisko", "Mozaisko [Mozhaysk]", (3618, 4991, 3786, 5049), ""),
    ("Vasna", "Vasna", (3485, 5092, 3585, 5140), ""),
    ("Kolom", "Kolom [Kolomna]", (3936, 4860, 4054, 4908), ""),
    ("Tereuetisko", "Tereuetisko", (4060, 4900, 4220, 4960), ""),
    ("Ocka fl.", "Ocka river [Oka]", (3800, 5130, 3880, 5240), ""),
    ("Smolensko", "Smolensko [Smolensk]", (2760, 5460, 2928, 5518), ""),
    ("Vstiuge", "Vstiuge [Veliky Ustyug]", (4780, 3470, 4900, 3530), ""),
    ("Strelna", "Strelna", (5030, 3510, 5140, 3560), ""),
    ("Iug fl.", "Iug river [Yug]", (5130, 3530, 5230, 3600), ""),
    ("Bobrouesko", "Bobrouesko", (4950, 3600, 5130, 3660), ""),
    ("Coubensko lacus", "Coubensko lake [Lake Kubenskoye]", (4280, 3620, 4480, 3680), ""),
    ("Sughaua fl.", "Sughaua river [Sukhona]", (4380, 3670, 4580, 3730), ""),
    ("Brousensko", "Brousensko", (4880, 3710, 5040, 3770), ""),
    ("Totma", "Totma", (4720, 3770, 4820, 3820), ""),
    ("Suchko", "Suchko", (4345, 3827, 4475, 3887), ""),
    ("Ousheia", "Ousheia", (5110, 3850, 5230, 3910), ""),
    ("Ghalets", "Ghalets [Galich]", (4500, 3910, 4620, 3960), ""),
    ("Choghloma", "Choghloma [Chukhloma]", (5170, 4042, 5348, 4092), ""),
    ("Volga fl.", "Volga river", (4370, 4120, 4560, 4180), ""),
    ("Plessa", "Plessa [Plyos]", (4230, 4206, 4300, 4316), ""),
    ("Knyssma", "Knyssma", (4440, 4240, 4600, 4300), ""),
    ("Iouriauich", "Iouriauich [Yuryevets]", (4518, 4205, 4728, 4295), ""),
    ("Balaghna", "Balaghna [Balakhna]", (4772, 4326, 4930, 4384), ""),
    ("Nisnouogorod", "Nisnouogorod [Nizhny Novgorod]", (4880, 4426, 5118, 4494), ""),
    ("Volga, Rha, uel Edel fl.", "Volga, Rha or Edel river [Volga]", (5037, 4270, 5527, 4340), ""),
    ("Vasiligorod", "Vasiligorod [Vasilsursk]", (5256, 4446, 5464, 4514), ""),
    ("Sura fl.", "Sura river", (5121, 4470, 5199, 4618), "Written along the river."),
    ("Shabogshar", "Shabogshar [Cheboksary]", (5483, 4379, 5673, 4479), ""),
    ("Suiatsko", "Suiatsko [Sviyazhsk]", (5712, 4410, 5830, 4478), ""),
    ("Cazane gorode", "Cazane gorode [the town of Kazan]", (5845, 4340, 6083, 4398), ""),
    ("Viatsko", "Viatsko [Vyatka]", (6193, 3970, 6321, 4018), ""),
    ("Viatska fl.", "Viatska river [Vyatka]", (6110, 3970, 6234, 4128), "Written along the river."),
    ("Cama fl.", "Cama river [Kama]", (6730, 4060, 6930, 4130), ""),
    ("Desma fl.", "Desma river", (4294, 4324, 4432, 4382), ""),
    ("Volodemer", "Volodemer [Vladimir]", (4142, 4644, 4360, 4702), ""),
    ("Morum", "Morum [Murom]", (4720, 4594, 4858, 4652), ""),
    ("Pereslaue", "Pereslaue [Pereslavl-Ryazansky]", (4348, 4754, 4526, 4812), ""),
    ("Cassim gorode", "Cassim gorode [Kasimov]", (4726, 4779, 4984, 4847), ""),
    ("Terekhoue", "Terekhoue", (4661, 4867, 4819, 4915), ""),
    ("Prona", "Prona", (4339, 4957, 4437, 5005), ""),
    ("Rezanskoy ozera", "Rezanskoy lake", (4370, 5050, 4520, 5130), ""),
    ("Samar fl.", "Samar river [Samara]", (6000, 4920, 6130, 5040), ""),
    ("Kirk bash", "Kirk bash", (6287, 4666, 6717, 4736), "The two words stand either side of a tree."),
    ("Volga fl.", "Volga river", (5500, 5221, 5670, 5341), ""),
    ("Vrgis fl.", "Vrgis river", (5580, 5375, 5730, 5455), ""),
    ("Ploga ozera", "Ploga lake", (4250, 5430, 4400, 5640), ""),
    ("Shakashick", "Shakashick", (7382, 5496, 7550, 5564), ""),
    ("Sost fl.", "Sost river", (2500, 5800, 2620, 5860), ""),
    ("Stara dowbe", "Stara dowbe", (2958, 5806, 3126, 5864), ""),
    ("Kiou", "Kiou [Kyiv]", (2146, 6026, 2214, 6074), ""),
    ("Desna fl.", "Desna river", (2436, 5965, 2584, 6033), ""),
    ("Boristhenes uel Neper fl.", "Boristhenes or Neper river [Dnieper]", (2200, 6280, 2300, 6900), "Written down the river."),
    ("Asou", "Asou [Azov]", (3512, 6640, 3590, 6688), ""),
    ("Don uel Tanais fl.", "Don or Tanais river [Don]", (3774, 6264, 4074, 6534), "Written along the river."),
    ("Sosna fl.", "Sosna river", (4130, 5920, 4260, 6140), "Written along the river."),
    ("Iuan ozera", "Iuan lake", (4946, 5675, 5184, 5733), ""),
    ("Ouruslaue fl.", "Ouruslaue river", (5460, 5780, 5560, 5950), "Written along the river."),
    ("Meshet", "Meshet", (5314, 6254, 5432, 6302), ""),
    ("Volga fl.", "Volga river", (5340, 6560, 5410, 6700), "Written along the river."),
    ("Stara Astracan", "Old Astrakhan", (5240, 7020, 5440, 7080), ""),
    ("Noua Astracan", "New Astrakhan", (5353, 7089, 5577, 7143), ""),
    ("Shalcane", "Shalcane", (5116, 7249, 5254, 7307), ""),
    ("Cirus fl.", "Cirus river [Kura]", (4631, 7527, 4749, 7585), ""),
    ("Acurghan [?]", "Acurghan [?]", (5978, 7056, 6108, 7176), ""),
    ("Boghnata", "Boghnata", (6146, 6956, 6296, 7086), ""),
    ("HORDA", "Horde", (6200, 6000, 6400, 6060), ""),
    ("Yaick fl.", "Yaick river [Ural]", (7277, 6026, 7407, 6176), "Written along the river."),
    ("HORDA", "Horde", (8016, 6272, 8214, 6320), ""),
    ("Baghtiar", "Baghtiar", (6930, 6720, 7000, 6880), "Written along the river."),
    ("Serachick", "Serachick [Saraychik]", (7064, 6786, 7232, 6874), ""),
    ("Yem fl.", "Yem river [Emba]", (7520, 6880, 7600, 7060), "Written along the river."),
    ("Mangusla", "Mangusla [Mangyshlak]", (7600, 7480, 7720, 7520), ""),
    ("Shaysure", "Shaysure", (9148, 8086, 9296, 8144), ""),
    ("Vrgence", "Vrgence [Urgench]", (9220, 8230, 9390, 8330), ""),
    ("Corasen parua", "Little Khorasan", (9116, 8745, 9344, 8803), "The note above says Khorasan was taken by the king of Persia in 1558."),
    ("Meshent", "Meshent", (9294, 9180, 9422, 9238), ""),
    ("Cante", "Cante", (9562, 8330, 9680, 8388), ""),
    ("Ougus fl.", "Ougus river [Oxus, the Amu Darya]", (9475, 8380, 9593, 8468), ""),
    ("Arduck fl.", "Arduck river", (9560, 8050, 9620, 8200), "Written along the river."),
    ("Mare", "Mare [Merv]", (9696, 8800, 9784, 8858), ""),
    ("Caracoll", "Caracoll [Karakul]", (10366, 8834, 10514, 8892), ""),
    ("Kyrmina", "Kyrmina [Kermine]", (10504, 8309, 10632, 8357), ""),
    ("Cosin", "Cosin", (10702, 8494, 10790, 8552), ""),
    ("Ghudoua", "Ghudoua [Gijduvan]", (10800, 8594, 10958, 8642), ""),
    ("Boghar", "Boghar [Bukhara]", (10768, 8714, 10906, 8772), ""),
    ("Amow fl.", "Amow river [Amu Darya]", (10690, 7800, 10750, 7940), "Written along the river."),
    ("Sur fl.", "Sur river", (10731, 6942, 10849, 7000), ""),
    ("Shamarcandia", "Shamarcandia [Samarkand]", (11164, 8772, 11412, 8830), ""),
    ("Kirshy", "Kirshy [Karshi]", (10967, 9257, 11055, 9315), ""),
    ("Corason magna", "Great Khorasan", (9880, 9617, 10148, 9675), ""),
    ("Balgh", "Balgh [Balkh]", (11208, 10062, 11296, 10120), ""),
    ("Taskent", "Taskent [Tashkent]", (12050, 8150, 12180, 8210), ""),
    ("Acsow", "Acsow", (12276, 8646, 12384, 8694), ""),
    ("Andeghen", "Andeghen [Andijan]", (12699, 9146, 12877, 9204), ""),
    ("Cascara", "Cascara [Kashgar]", (12930, 10130, 13060, 10190), ""),
    ("Tumensko", "Tumensko", (4650, 8240, 4810, 8300), ""),
    ("Shaueren", "Shaueren", (6620, 8410, 6780, 8470), ""),
    ("Backow", "Backow [Baku]", (6506, 8726, 6664, 8794), ""),
    ("Derben", "Derben [Derbent]", (6196, 8950, 6314, 9008), ""),
    ("Shamaghi", "Shamaghi [Shamakhi]", (5640, 9310, 5780, 9370), ""),
    ("Ardwen", "Ardwen", (5400, 9900, 5560, 9960), ""),
    ("Casby", "Casby [Qazvin]", (3790, 10480, 3898, 10548), ""),
]


def region(b):
    x0, y0, x1, y1 = b
    return {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0}


def sections(md):
    """The numbered sections of the texts file: number, label, box, [(latin, english)], notes."""
    out = []
    for part in re.split(r"\n## ", md)[1:]:
        head, _, body = part.partition("\n")
        m = re.match(r"(\d+)\. (.+?)(?: \((\d+), (\d+), (\d+), (\d+)\))?$", head.strip())
        n, label = int(m[1]), m[2].strip()
        box = tuple(int(v) for v in m.groups()[2:]) if m[3] else None
        pairs = re.findall(r"\*\*Latin[^*]*\*\*\s*(.+?)\n\s*\*\*English\.\*\*\s*(.+?)(?=\n\s*\*\*Latin|\n\s*\(|\Z)", body, re.S)
        notes = [re.sub(r"^Notes?: ", "", " ".join(x.split())) for x in re.findall(r"^\((.+)\)\s*$", body, re.M)]
        out.append((n, label, box, [(l.strip(), e.strip()) for l, e in pairs], notes))
    return out


def main(texts_md):
    md = Path(texts_md).read_text(encoding="utf-8")
    anns = []

    def add(category, label, original, translation, box, note, source, tour, lang="la"):
        anns.append({"id": f"m{len(anns) + 1:03d}", "view": "map", "category": category, "tour": tour, "confidence": "high",
                     "label": label, "region": region(box), "region_approx": True,
                     "text": {"lang": lang, "original": original, "translation": translation, "commentary": note,
                              "source": [source]}})

    texts = f"{READ}, 9 Dec 2026, cross-checked with Ortelius's copy of 1570 and checked again on the scan on 21 Dec 2026. Box placed by eye."
    names = f"{READ}, 21 Dec 2026. Box placed by eye."
    done = 0
    for n, label, box, pairs, notes in sections(md):
        if n == 28:  # the smaller texts are listed below
            continue
        cat, short = SECTIONS.get(n, ("inscription", label))
        boxes = TURKMEN_BOXES if n == 18 else [box]
        assert len(boxes) == len(pairs) and all(boxes), (n, label, len(pairs))
        for i, ((la, en), b) in enumerate(zip(pairs, boxes)):
            name = short if len(pairs) == 1 else f"{short} ({'left' if i == 0 else 'right'} frame)"
            add(cat, {"en": name}, la, en, b, "\n".join(notes), texts, True)
            done += 1
    for orig, tr, box, note in RULERS:
        add("ruler", {"la": orig, "en": tr}, orig, tr, box, note, names, True)
    for cat, label, orig, tr, box, note in SMALL:
        add(cat, {"en": label}, orig, tr, box, note, names, cat != "cardinal", "en" if cat == "illustration" else "la")
    for orig, tr, box, note in REGIONS:
        add("toponym", {"la": orig, "en": tr}, orig, tr, box, note, names, False)
    for orig, tr, box, note in PLACES:
        add("placename", {"la": orig, "en": tr}, orig, tr, box, note, names, False)
    for a in anns:
        r = a["region"]
        assert 0 <= r["x"] and r["x"] + r["w"] <= MAP_W and 0 <= r["y"] and r["y"] + r["h"] <= MAP_H and r["w"] > 0 and r["h"] > 0, a

    out = {
        "_comment": "Generated by scripts/build_jenkinson.py from the texts file and the names in the script. Boxes by eye, approximate.",
        "id": ID,
        "title": {"la": "Nova absolutaque Russiae, Moscoviae et Tartariae descriptio", "en": "A New and Complete Description of Russia, Muscovy and Tartary"},
        "short": {"en": "Jenkinson, Russia, 1562"},
        "creator": "Anthony Jenkinson (1529–1611); published by Clement Adams, engraved by Nicholas Reynolds",
        "date": "London, 1562",
        "notice": ("Machine transcription and translation (an AI model, Claude, 9 and 21 Dec 2026), not yet reviewed by a specialist. "
                   "[?] marks an uncertain reading. The texts were cross-checked with Ortelius's copy of the map (1570). "
                   f"The {len(PLACES)} towns, rivers and lakes are a first reading; some names on the map are still missing. "
                   "The boxes were placed by eye and are approximate."),
        "catalogue": {
            "repository": "Wrocław University Library (Biblioteka Uniwersytecka we Wrocławiu), cartographic collection",
            "reference": "The only known copy of the map, found in 1987 and bought by the Wrocław University Library (K. Szykuła, Belgeo 2008). It is dated 1562 on the map; Szykuła argues from the Sidney arms, granted in 1566, for about 1567. Ortelius copied it in his Theatrum (1570), de Jode in part",
            "extent": "Map, with dedication and the arms of Sir Henry Sidney",
            "digitised": f"{MAP_W:,} × {MAP_H:,} px (Wrocław University Library)",
            "credit": "Biblioteka Uniwersytecka we Wrocławiu",
        },
        "description": "\n".join([
            "Anthony Jenkinson, agent of the Muscovy Company, travelled from the White Sea to Moscow in 1557, and on down the Volga and across the Caspian to Bukhara in 1558–1559. This map, published in London in 1562 and dedicated by Clement Adams to Sir Henry Sidney, sets out what he saw and heard: Muscovy under Ivan IV, the newly conquered khanates of Kazan and Astrakhan, and the steppe of the Nogais, Kazakhs, Turkmens and Kirghiz as far as Kashgar and the road to Cathay.",
            f"The {done} texts on the map, the {len(RULERS)} rulers shown enthroned, and {len(REGIONS) + len(PLACES)} names can be read in the panel, in Latin and English: the titles of the tsar, the Golden Old Woman of the Ob, the petrified horde, the Kirghiz who hang their dead in trees, Samarkand and the tomb of Tamerlane.",
        ]),
        "quiet": ["placename"],
        "categories": {"toponym": "Peoples, regions and seas", "inscription": "Note", "ruler": "Ruler", "diagram": "Scale",
                       "colophon": "Privilege", "cardinal": "Compass word", "illustration": "Arms"},
        "views": [{"id": "map", "label": {"en": "Map"}, "tileSource": MAP_TILES, "width": MAP_W, "height": MAP_H}],
        "annotations": anns,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{done} texts, {len(RULERS)} rulers, {len(SMALL)} small items, {len(REGIONS)} regions, {len(PLACES)} places -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
