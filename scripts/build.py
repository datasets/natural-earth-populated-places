"""Builds data/*.csv from the Natural Earth 5.1.2 ZIP in archive/. Python 3, no dependencies.
python3 scripts/build.py
"""
import csv, io, os, sys, tempfile, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from dbf import read_dbf

ZIP = 'archive/ne_10m_populated_places-5.1.2.zip'
LANGS = ['en', 'ar', 'bn', 'de', 'el', 'es', 'fa', 'fr', 'he', 'hi', 'hu', 'id', 'it', 'ja', 'ko', 'nl', 'pl', 'pt', 'ru', 'sv', 'tr', 'uk', 'ur', 'vi', 'zh', 'zht']

with zipfile.ZipFile(ZIP) as z, tempfile.TemporaryDirectory() as tmp:
    assert z.read('ne_10m_populated_places.VERSION.txt').decode().strip() == '5.1.2'
    z.extract('ne_10m_populated_places.dbf', tmp)
    fields, rows = read_dbf(os.path.join(tmp, 'ne_10m_populated_places.dbf'))

def num(v):
    """DBF numerics: drop a trailing .0; -99 (Natural Earth's 'none') and ** (a DBF null) are blank."""
    if v in ('', '-99', '-99.0') or set(v) == {'*'}:
        return ''
    f = float(v)
    return str(int(f)) if f.is_integer() else v

def code(v):
    return '' if v in ('', '-99') else v

def ident(v):
    return '' if v in ('', '0', '-1', '-99') or set(v) == {'*'} else str(int(float(v)))

rows.sort(key=lambda r: int(float(r['NE_ID'])))
out = []
for r in rows:
    out.append({
        'ne_id': int(float(r['NE_ID'])),
        'name': r['NAME'],
        'name_en': r['NAME_EN'],
        'name_ascii': r['NAMEASCII'],
        'name_alt': r['NAMEALT'],
        'feature_class': r['FEATURECLA'],
        'is_national_capital': 'true' if r['ADM0CAP'] == '1' else 'false',
        'capital_type': r['CAPIN'],
        'country': r['ADM0NAME'],
        'country_code': code(r['ADM0_A3']),
        'iso_a2': code(r['ISO_A2']),
        'sovereign': r['SOV0NAME'],
        'sovereign_code': code(r['SOV_A3']),
        'admin1': r['ADM1NAME'],
        'latitude': r['LATITUDE'],
        'longitude': r['LONGITUDE'],
        'pop_max': num(r['POP_MAX']),
        'pop_min': num(r['POP_MIN']),
        'is_megacity': 'true' if r['MEGACITY'] == '1' else 'false',
        'is_world_city': 'true' if r['WORLDCITY'] == '1' else 'false',
        'scale_rank': num(r['SCALERANK']),
        'label_rank': num(r['LABELRANK']),
        'min_zoom': num(r['MIN_ZOOM']),
        'timezone': r['TIMEZONE'],
        'wikidata_id': r['WIKIDATAID'],
        'geonames_id': ident(r['GEONAMESID']),
    })

os.makedirs('data', exist_ok=True)
with open('data/populated-places.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(out)

names = []
for r in rows:
    for lang in LANGS:
        v = r['NAME_' + lang.upper()]
        if v:
            names.append({'ne_id': int(float(r['NE_ID'])), 'language': 'zh-Hant' if lang == 'zht' else lang, 'name': v})
with open('data/place-names.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['ne_id', 'language', 'name'], lineterminator='\n')
    w.writeheader()
    w.writerows(names)
print(f'places {len(out)}, names {len(names)}')
