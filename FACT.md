# Fact check: natural-earth-populated-places

Claims: description, README lede, "What stands out", data and caveat counts, chart title/description.

```sh
python3 - <<'PY'
import csv,collections
R=list(csv.DictReader(open('data/populated-places.csv')))
c=collections.Counter(r['country'] for r in R); print(len(R), len(c), c.most_common(5))
print(sum(r['is_national_capital']=='true' for r in R), sum(r['feature_class'].startswith('Admin-1') for r in R), sum(1 for r in R if r['wikidata_id']))
print(sum(1 for r in R if r['scale_rank'] and int(r['scale_rank'])<=4), sum(1 for _ in open('data/place-names.csv'))-1)
PY
```

Rebuild: `python3 scripts/build.py` leaves `data/` unchanged. Cross-check against the source DBF inside the archived ZIP (e.g. with any shapefile reader): Tokyo NE_ID 1159151609, POP_MAX 35676000, LATITUDE 35.686963.
