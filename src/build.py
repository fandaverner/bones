import json
# souřadnice v px výřezu při 200 dpi; pin = konec popiskové čáry (kam se píše), tgt = kam čára ukazuje, reg = oblast u závorek
FIG = [
 {
  "id": "leg",
  "title": "Dolní končetina",
  "w": 357,
  "h": 638,
  "items": [
   {
    "id": "coxae",
    "la": "os coxae",
    "cz": "kost pánevní",
    "pin": [
     286,
     80
    ],
    "reg": [
     62,
     12,
     120,
     135
    ],
    "fact": "Srůstá ze tří kostí – kyčelní, stydké a sedací – které se potkávají v jamce kyčelního kloubu (acetabulum). Srůst je hotový kolem 16.–18. roku."
   },
   {
    "id": "l_sacrum",
    "la": "os sacrum",
    "cz": "kost křížová",
    "pin": [
     240,
     49
    ],
    "tgt": [
     [
      160,
      44
     ]
    ],
    "fact": "Vzniká srůstem pěti křížových obratlů a je klínem vsazená mezi obě kosti pánevní. Proč „svatá kost“, se přesně neví."
   },
   {
    "id": "pubis",
    "la": "os pubis",
    "cz": "kost stydká",
    "pin": [
     240,
     82
    ],
    "tgt": [
     [
      149,
      102
     ]
    ],
    "fact": "Obě stydké kosti se vpředu spojují chrupavkou – spona stydká (symphysis pubica)."
   },
   {
    "id": "ischii",
    "la": "os ischii",
    "cz": "kost sedací",
    "pin": [
     240,
     115
    ],
    "tgt": [
     [
      154,
      128
     ]
    ],
    "fact": "Právě teď na ní nejspíš sedíš – na jejím hrbolu (tuber ischiadicum)."
   },
   {
    "id": "femur",
    "la": "femur",
    "cz": "kost stehenní",
    "pin": [
     272,
     200
    ],
    "tgt": [
     [
      125,
      236
     ]
    ],
    "fact": "Nejdelší a nejsilnější kost těla, zhruba čtvrtina tělesné výšky. Snese zatížení několika tun."
   },
   {
    "id": "patella",
    "la": "patella",
    "cz": "čéška",
    "pin": [
     245,
     285
    ],
    "tgt": [
     [
      150,
      318
     ]
    ],
    "fact": "Největší sezamská kost – je zarostlá ve šlaše čtyřhlavého svalu stehenního a funguje jako kladka."
   },
   {
    "id": "cruris",
    "la": "crus",
    "cz": "bérec",
    "alt": [
     "ossa cruris",
     "skeleton cruris"
    ],
    "pin": [
     68,
     450
    ],
    "reg": [
     108,
     330,
     100,
     228
    ],
    "fact": "Bérec (crus, cruris) tvoří dvě kosti: holenní a lýtková."
   },
   {
    "id": "tibia",
    "la": "tibia",
    "cz": "kost holenní",
    "pin": [
     279,
     384
    ],
    "tgt": [
     [
      152,
      428
     ]
    ],
    "fact": "Nese skoro celou váhu těla. Její přední hranu nahmatáš hned pod kůží – proto kopanec do holeně tolik bolí. Tibia byla i latinsky flétna."
   },
   {
    "id": "fibula",
    "la": "fibula",
    "cz": "kost lýtková",
    "pin": [
     281,
     445
    ],
    "tgt": [
     [
      146,
      478
     ]
    ],
    "fact": "Tenká kost na zevní straně bérce, váhu skoro nenese. Její dolní konec tvoří zevní kotník. Fibula = spona, jehlice."
   },
   {
    "id": "tarsi",
    "la": "ossa tarsi",
    "cz": "kosti zánártní",
    "alt": [
     "tarsus"
    ],
    "pin": [
     282,
     512
    ],
    "tgt": [
     [
      184,
      547
     ]
    ],
    "fact": "Sedm kostí, mezi nimi hlezenní kost (talus) a patní kost (calcaneus), největší kost nohy."
   },
   {
    "id": "metatarsi",
    "la": "ossa metatarsi",
    "cz": "kosti nártní",
    "alt": [
     "metatarsus"
    ],
    "pin": [
     282,
     548
    ],
    "tgt": [
     [
      186,
      562
     ]
    ],
    "fact": "Pět kostí nártu. Únavová zlomenina druhé nártní kosti se říká pochodová – trápila vojáky na dlouhých pochodech."
   },
   {
    "id": "phal_p",
    "la": "phalanges",
    "cz": "články prstů",
    "alt": [
     "phalanges digitorum",
     "ossa digitorum"
    ],
    "pin": [
     282,
     583
    ],
    "tgt": [
     [
      171,
      600
     ],
     [
      157,
      597
     ]
    ],
    "fact": "Palec má dva články, ostatní prsty tři – na noze je jich tedy 14. Falanga byl řecký šik vojáků v řadě."
   },
   {
    "id": "pedis",
    "la": "pes",
    "cz": "noha",
    "alt": [
     "ossa pedis",
     "skeleton pedis"
    ],
    "pin": [
     99,
     589
    ],
    "reg": [
     112,
     535,
     100,
     95
    ],
    "fact": "Noha má 26 kostí – obě nohy dohromady skoro čtvrtinu všech kostí těla."
   }
  ]
 },
 {
  "id": "arm",
  "title": "Horní končetina",
  "w": 444,
  "h": 821,
  "items": [
   {
    "id": "clavicula",
    "la": "clavicula",
    "cz": "kost klíční",
    "pin": [
     30,
     75
    ],
    "tgt": [
     [
      215,
      105
     ]
    ],
    "fact": "Jediné kostěné spojení paže s trupem a jedna z nejčastěji zlomených kostí. Clavicula = klíček."
   },
   {
    "id": "scapula",
    "la": "scapula",
    "cz": "lopatka",
    "pin": [
     415,
     240
    ],
    "tgt": [
     [
      290,
      190
     ]
    ],
    "fact": "Plochá trojúhelníková kost, ke které se upíná 17 svalů. Kloubní jamka ramene je na ní překvapivě mělká."
   },
   {
    "id": "humerus",
    "la": "humerus",
    "cz": "kost pažní",
    "pin": [
     32,
     213
    ],
    "tgt": [
     [
      190,
      240
     ]
    ],
    "fact": "Když se „uhodíš do brňavky“, mačkáš loketní nerv proti kosti pažní – odtud anglické funny bone."
   },
   {
    "id": "antebrachii",
    "la": "antebrachium",
    "cz": "předloktí",
    "alt": [
     "ossa antebrachii",
     "skeleton antebrachii"
    ],
    "pin": [
     45,
     518
    ],
    "reg": [
     100,
     395,
     145,
     235
    ],
    "fact": "Předloktí tvoří vřetenní a loketní kost. Při otáčení dlaně se vřetenní kost kříží přes loketní."
   },
   {
    "id": "radius",
    "la": "radius",
    "cz": "kost vřetenní",
    "pin": [
     386,
     460
    ],
    "tgt": [
     [
      159,
      509
     ]
    ],
    "fact": "Leží na straně palce. Zlomenina jejího dolního konce při pádu na dlaň je nejčastější zlomeninou vůbec."
   },
   {
    "id": "ulna",
    "la": "ulna",
    "cz": "kost loketní",
    "pin": [
     376,
     531
    ],
    "tgt": [
     [
      174,
      561
     ]
    ],
    "fact": "Leží na straně malíku. Její výběžek olecranon je ta tvrdá špička lokte, o kterou se opíráš."
   },
   {
    "id": "carpi",
    "la": "ossa carpi",
    "cz": "kosti zápěstní",
    "alt": [
     "carpus"
    ],
    "pin": [
     328,
     663
    ],
    "tgt": [
     [
      155,
      645
     ]
    ],
    "fact": "Osm drobných kostí ve dvou řadách. Nejčastěji se z nich láme člunková kost (os scaphoideum) při pádu na nataženou ruku."
   },
   {
    "id": "metacarpi",
    "la": "ossa metacarpi",
    "cz": "kosti záprstní",
    "alt": [
     "metacarpus"
    ],
    "pin": [
     326,
     724
    ],
    "tgt": [
     [
      146,
      677
     ]
    ],
    "fact": "Pět kostí dlaně. Zlomenina páté záprstní kosti se přezdívá boxerská – vzniká úderem pěstí."
   },
   {
    "id": "phal_m",
    "la": "phalanges",
    "cz": "články prstů",
    "alt": [
     "phalanges digitorum",
     "ossa digitorum"
    ],
    "pin": [
     329,
     778
    ],
    "tgt": [
     [
      151,
      726
     ],
     [
      129,
      760
     ]
    ],
    "fact": "Ruka má 14 článků prstů: palec dva, ostatní prsty po třech."
   },
   {
    "id": "manus",
    "la": "manus",
    "cz": "ruka",
    "alt": [
     "ossa manus",
     "skeleton manus"
    ],
    "pin": [
     22,
     700
    ],
    "reg": [
     50,
     612,
     180,
     182
    ],
    "fact": "Ruka má 27 kostí – zápěstí 8, záprstí 5 a články prstů 14."
   }
  ]
 },
 {
  "id": "pelvis",
  "title": "Pánev a kyčel",
  "w": 462,
  "h": 462,
  "items": [
   {
    "id": "p_ilium",
    "la": "os ilium",
    "cz": "kost kyčelní",
    "draw": 1,
    "pin": [
     440,
     60
    ],
    "tgt": [
     [
      232,
      80
     ]
    ],
    "fact": "Lopata kosti kyčelní nese hřeben (crista iliaca), ze kterého se odebírá kostní štěp pro transplantace."
   },
   {
    "id": "p_sacrum",
    "la": "os sacrum",
    "cz": "kost křížová",
    "draw": 1,
    "pin": [
     440,
     125
    ],
    "tgt": [
     [
      148,
      111
     ]
    ],
    "fact": "Vzniká srůstem pěti křížových obratlů a je klínem vsazená mezi obě kosti pánevní. Proč „svatá kost“, se přesně neví."
   },
   {
    "id": "p_pubis",
    "la": "os pubis",
    "cz": "kost stydká",
    "draw": 1,
    "pin": [
     440,
     190
    ],
    "tgt": [
     [
      167,
      175
     ]
    ],
    "fact": "Pravá a levá stydká kost se potkávají vpředu ve sponě stydké."
   },
   {
    "id": "p_ischii",
    "la": "os ischii",
    "cz": "kost sedací",
    "draw": 1,
    "pin": [
     440,
     250
    ],
    "tgt": [
     [
      190,
      216
     ]
    ],
    "fact": "Spolu s kostí stydkou ohraničuje největší otvor kostry – foramen obturatum."
   },
   {
    "id": "p_femur",
    "la": "femur",
    "cz": "kost stehenní",
    "draw": 1,
    "pin": [
     440,
     365
    ],
    "tgt": [
     [
      258,
      364
     ]
    ],
    "fact": "Nejdelší kost těla. Ve stáří se nejčastěji láme její krček."
   }
  ]
 },
 {
  "id": "ribs",
  "title": "Hrudník",
  "w": 485,
  "h": 351,
  "items": [
   {
    "id": "r_vt",
    "la": "vertebrae thoracicae",
    "cz": "hrudní obratle",
    "alt": [
     "vertebra thoracica"
    ],
    "draw": 1,
    "pin": [
     462,
     27
    ],
    "tgt": [
     [
      240,
      30
     ]
    ],
    "fact": "Dvanáct obratlů, ke kterým jsou kloubně připojena žebra."
   },
   {
    "id": "r_man",
    "la": "manubrium sterni",
    "cz": "rukojeť kosti hrudní",
    "draw": 1,
    "pin": [
     462,
     67
    ],
    "tgt": [
     [
      237,
      67
     ]
    ],
    "fact": "Hrudní kost připomíná meč: manubrium je rukojeť, tělo čepel a mečovitý výběžek hrot."
   },
   {
    "id": "r_cart",
    "la": "cartilago costalis",
    "cz": "žeberní chrupavka",
    "alt": [
     "cartilagines costales"
    ],
    "draw": 1,
    "pin": [
     462,
     122
    ],
    "tgt": [
     [
      275,
      122
     ]
    ],
    "fact": "Pružné chrupavky umožňují hrudníku rozpínat se při nádechu."
   },
   {
    "id": "r_xiph",
    "la": "processus xiphoideus",
    "cz": "mečovitý výběžek",
    "draw": 1,
    "pin": [
     462,
     190
    ],
    "tgt": [
     [
      235,
      193
     ]
    ],
    "fact": "Xiphos je řecky meč. Dlouho zůstává chrupavčitý a kostnatí až v dospělosti."
   },
   {
    "id": "r_arc",
    "la": "arcus costalis",
    "cz": "žeberní oblouk",
    "draw": 1,
    "pin": [
     462,
     228
    ],
    "tgt": [
     [
      293,
      213
     ]
    ],
    "fact": "Oblouk ze spojených chrupavek 7.–10. žebra; na dolním okraji hrudníku ho snadno nahmatáš."
   },
   {
    "id": "r_lumb",
    "la": "vertebrae lumbales",
    "cz": "bederní obratle",
    "alt": [
     "vertebra lumbalis"
    ],
    "draw": 1,
    "pin": [
     462,
     268
    ],
    "tgt": [
     [
      233,
      263
     ]
    ],
    "fact": "Pět největších obratlů páteře; na obrázku je první z nich podepsaný anglicky „First lumbar“."
   },
   {
    "id": "r_stern",
    "la": "sternum",
    "cz": "kost hrudní",
    "draw": 1,
    "pin": [
     22,
     60
    ],
    "tgt": [
     [
      237,
      120
     ]
    ],
    "fact": "Plochá kost uprostřed hrudníku; při masáži srdce se tlačí na její dolní polovinu."
   },
   {
    "id": "r_verae",
    "la": "costae verae",
    "cz": "pravá žebra",
    "draw": 1,
    "pin": [
     22,
     113
    ],
    "tgt": [
     [
      143,
      113
     ]
    ],
    "fact": "Žebra 1.–7. se vlastní chrupavkou připojují přímo ke kosti hrudní."
   },
   {
    "id": "r_corp",
    "la": "corpus sterni",
    "cz": "tělo kosti hrudní",
    "draw": 1,
    "pin": [
     22,
     165
    ],
    "tgt": [
     [
      237,
      150
     ]
    ],
    "fact": "Nejdelší část hrudní kosti, vzniká srůstem čtyř kostních segmentů."
   },
   {
    "id": "r_spur",
    "la": "costae spuriae",
    "cz": "nepravá žebra",
    "draw": 1,
    "pin": [
     22,
     230
    ],
    "tgt": [
     [
      137,
      230
     ]
    ],
    "fact": "Žebra 8.–10. se ke kosti hrudní nepřipojují přímo, ale přes chrupavku žebra nad sebou."
   },
   {
    "id": "r_fluct",
    "la": "costae fluctuantes",
    "cz": "volná žebra",
    "draw": 1,
    "pin": [
     22,
     293
    ],
    "tgt": [
     [
      157,
      293
     ]
    ],
    "fact": "11. a 12. žebro končí volně ve svalech břišní stěny."
   }
  ]
 },
 {
  "id": "skull",
  "title": "Lebka",
  "w": 817,
  "h": 396,
  "items": [
   {
    "id": "f_front",
    "la": "os frontale",
    "cz": "kost čelní",
    "pin": [
     12,
     124
    ],
    "tgt": [
     [
      180,
      170
     ]
    ],
    "fact": "U novorozence je ze dvou polovin, které srůstají kolem druhého roku věku."
   },
   {
    "id": "f_nas",
    "la": "os nasale",
    "cz": "kost nosní",
    "pin": [
     13,
     176
    ],
    "tgt": [
     [
      213,
      190
     ]
    ],
    "fact": "Dvě drobné kosti tvoří jen kořen nosu – zbytek nosu je chrupavka."
   },
   {
    "id": "f_zyg",
    "la": "os zygomaticum",
    "cz": "kost jařmová (lícní)",
    "pin": [
     13,
     231
    ],
    "tgt": [
     [
      162,
      222
     ]
    ],
    "fact": "Dává tváři lícní kosti. Zygon je řecky jho – spojuje obličej se spánkem."
   },
   {
    "id": "f_max",
    "la": "maxilla",
    "cz": "horní čelist",
    "pin": [
     15,
     286
    ],
    "tgt": [
     [
      205,
      252
     ]
    ],
    "fact": "Nese horní zuby a ukrývá největší vedlejší dutinu nosní – sinus maxillaris."
   },
   {
    "id": "f_mand",
    "la": "mandibula",
    "cz": "dolní čelist",
    "pin": [
     17,
     340
    ],
    "tgt": [
     [
      208,
      300
     ]
    ],
    "fact": "Jediná pohyblivá kost lebky a nejsilnější kost obličeje."
   },
   {
    "id": "l_front",
    "la": "os frontale",
    "cz": "kost čelní",
    "pin": [
     348,
     95
    ],
    "tgt": [
     [
      450,
      133
     ]
    ],
    "fact": "Tvoří čelo a strop očnic. Uvnitř je čelní dutina."
   },
   {
    "id": "l_cor",
    "la": "sutura coronalis",
    "cz": "šev věncový",
    "pin": [
     618,
     43
    ],
    "tgt": [
     [
      529,
      85
     ]
    ],
    "fact": "Šev mezi kostí čelní a temenními – vede tudy, kudy by seděla koruna (corona)."
   },
   {
    "id": "l_par",
    "la": "os parietale",
    "cz": "kost temenní",
    "pin": [
     744,
     41
    ],
    "tgt": [
     [
      598,
      112
     ]
    ],
    "fact": "Párová kost klenby lebeční; paries = stěna."
   },
   {
    "id": "l_temp",
    "la": "os temporale",
    "cz": "kost spánková",
    "pin": [
     767,
     152
    ],
    "tgt": [
     [
      560,
      183
     ]
    ],
    "fact": "Ukrývá střední a vnitřní ucho se sluchovými kůstkami. Tempus = čas – na spáncích se nejdřív šediví."
   },
   {
    "id": "l_occ",
    "la": "os occipitale",
    "cz": "kost týlní",
    "pin": [
     767,
     219
    ],
    "tgt": [
     [
      645,
      194
     ]
    ],
    "fact": "Má velký týlní otvor (foramen magnum), kudy prochází mícha."
   },
   {
    "id": "l_sph",
    "la": "os sphenoidale",
    "cz": "kost klínová (velké křídlo)",
    "pin": [
     653,
     333
    ],
    "tgt": [
     [
      502,
      180
     ]
    ],
    "fact": "Z boku je vidět jen velké křídlo (ala major) ve spánkové jámě hned za okrajem očnice. Celá kost má tvar motýla a stýká se se všemi kostmi mozkovny.",
    "alt": [
     "ala major ossis sphenoidalis"
    ]
   },
   {
    "id": "l_arc",
    "la": "arcus zygomaticus",
    "cz": "jařmový oblouk",
    "pin": [
     754,
     300
    ],
    "tgt": [
     [
      542,
      211
     ]
    ],
    "fact": "Most z výběžku kosti jařmové a výběžku kosti spánkové. Pod ním prochází spánkový sval k dolní čelisti.",
    "alt": []
   },
   {
    "id": "l_eth",
    "la": "os lacrimale",
    "cz": "kost slzní",
    "pin": [
     329,
     224
    ],
    "tgt": [
     [
      464,
      188
     ]
    ],
    "fact": "Nejmenší kost obličeje, velká asi jako nehet malíčku. Ve vnitřní stěně očnice tvoří žlábek pro slzný váček."
   }
  ]
 }
]
imgs = json.load(open('src/imgs.json'))
html = open('src/template.html').read().replace('__IMGS__', json.dumps(imgs)).replace('__DATA__', json.dumps(FIG, ensure_ascii=False))
import os,sys
L=os.environ.get('LINGUA','latina.html');O=os.environ.get('OSSA','index.html');D=os.environ.get('OUT','.')
open(os.path.join(D,'index.html'),'w').write(html.replace('__LINGUA_LINK__',L))
open(os.path.join(D,'latina.html'),'w').write(open('src/latina.html').read().replace('__OSSA_LINK__',O))
print(len(html))
