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

# Province names whose letters were lost in Natural Earth's own file ('?' for a Vietnamese or Azerbaijani letter); repaired here.
ADMIN1_REPAIRS = {
    'L?ng Son': 'Lạng Sơn',
    'Ðông B?c': 'Đông Bắc',
    'H?i Duong': 'Hải Dương',
    'Qu?ng Tr?': 'Quảng Trị',
    'Ð?ng Tháp': 'Đồng Tháp',
    'B?n Tre': 'Bến Tre',
    'Cao B?ng': 'Cao Bằng',
    'G?d?b?y': 'Gədəbəy',
    'Q?b?l?': 'Qəbələ',
    'G?nc?': 'Gəncə',
    'Qu?ng Ninh': 'Quảng Ninh',
    'Phú Th?': 'Phú Thọ',
    'B?c Giang': 'Bắc Giang',
    'Lâm Ð?ng': 'Lâm Đồng',
    'Ninh Thu?n': 'Ninh Thuận',
    'BNnh Phu?c': 'Bình Phước',
    'Qu?ng Nam': 'Quảng Nam',
    'Qu?ng Ngãi': 'Quảng Ngãi',
    'Bà R?a - Vung Tàu': 'Bà Rịa - Vũng Tàu',
    'Bình Thu?n': 'Bình Thuận',
    'B?c Liêu': 'Bạc Liêu',
    'Ãstfold': 'Østfold',
    '?li Bayramli': 'Əli Bayramlı',
    'S?ki': 'Şəki',
    'Z?ngilan': 'Zəngilan',
    'Nam n?nh': 'Nam Định',
    'Ngh? An': 'Nghệ An',
    'Qu?ng Bình': 'Quảng Bình',
    'Bình Ð?nh': 'Bình Định',
    'Th?a Thiên - Hu?': 'Thừa Thiên - Huế',
    'Ðông Nam B?': 'Đông Nam Bộ',
    'd?ng b?ng sông C?u Long': 'Đồng bằng sông Cửu Long',
    'Ðà N?ng': 'Đà Nẵng',
    'H? Chí Minh city': 'Hồ Chí Minh city',
    'Vi?n Bi': 'Điện Biên',
}

def num(v):
    """DBF numerics: drop a trailing .0; -99 (Natural Earth's 'none') and ** (a DBF null) are blank."""
    if v in ('', '-99', '-99.0') or set(v) == {'*'}:
        return ''
    f = float(v)
    return str(int(f)) if f.is_integer() else v

def code(v):
    return '' if v in ('', '-99') else v

def ident(v):
    return '' if v in ('', '0') or v.startswith('-') or set(v) == {'*'} else str(int(float(v)))

# Natural Earth gives these cities the GeoNames number and time zone of a namesake elsewhere (Prague has Prague, Oklahoma).
# The right ones, by ne_id, from GeoNames (geonames.org, CC BY 4.0), checked against Wikidata on 26 December 2026.
PLACE_REPAIRS = {
    1159146033: ('3580661', 'America/Cayman'),  # George Town
    1159146037: ('3042237', 'Europe/Isle_of_Man'),  # Douglas
    1159146057: ('3577154', 'America/Aruba'),  # Oranjestad
    1159146373: ('2653822', 'Europe/London'),  # Cardiff
    1159148623: ('266826', 'Asia/Beirut'),  # Ṭarābulus
    1159149085: ('1821274', 'Asia/Macau'),  # Macau
    1159149089: ('3041563', 'Europe/Andorra'),  # Andorra
    1159150339: ('3374036', 'America/Barbados'),  # Bridgetown
    1159150431: ('3577887', 'America/St_Vincent'),  # Kingstown
    1159150433: ('3576812', 'America/St_Lucia'),  # Castries
    1159150469: ('3441575', 'America/Montevideo'),  # Montevideo
    1159150621: ('3439389', 'America/Asuncion'),  # Asunción
    1159150719: ('1248991', 'Asia/Colombo'),  # Colombo
    1159150849: ('3621849', 'America/Costa_Rica'),  # San José
    1159150853: ('3583361', 'America/El_Salvador'),  # San Salvador
    1159150931: ('3868626', 'America/Santiago'),  # Valparaíso
    1159151195: ('2410763', 'Africa/Sao_Tome'),  # São Tomé
    1159151197: ('4035413', 'Pacific/Apia'),  # Apia
    1159151201: ('1282027', 'Indian/Maldives'),  # Malé
    1159151359: ('3067696', 'Europe/Prague'),  # Prague
    1159151401: ('3492908', 'America/Santo_Domingo'),  # Santo Domingo
    1159151615: ('3871336', 'America/Santiago'),  # Santiago
    1159151699: ('2179537', 'Pacific/Auckland'),  # Wellington
    1159151591: (None, 'Africa/Lagos'),  # Lagos: only the time zone was wrong (Europe/Athens)
}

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
        'admin1': ADMIN1_REPAIRS.get(r['ADM1NAME'], r['ADM1NAME']),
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

for r in out:
    if r['ne_id'] in PLACE_REPAIRS:
        g, z = PLACE_REPAIRS.pop(r['ne_id'])
        r['geonames_id'], r['timezone'] = g or r['geonames_id'], z
assert not PLACE_REPAIRS, 'a repaired place is no longer in the file'

os.makedirs('data', exist_ok=True)
assert not [r for r in out if '?' in r['admin1']], 'broken letters left in admin1'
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
