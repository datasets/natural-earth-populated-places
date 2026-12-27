This world map marks 40 places in Antarctica and only 14 in the Netherlands. It labels 7,342 cities and towns, including nearly every national capital and many state and provincial capitals, each with coordinates, its country and province, its name in 24 other languages, Wikidata and GeoNames IDs, and the ranks mapmakers use to decide which places to show at each zoom level. It is Natural Earth's 1:10m populated places layer (version 5.1.2), the public-domain base data behind countless maps, as plain CSV.

## What stands out

- **Places are picked for the map, not by size.** Natural Earth favours "regional significance over population census", so sparsely settled countries get many small towns: nearly a fifth of all places are in the United States (769) or Russia (585), ahead of China (400), Brazil (392) and Canada (255).
- **Almost every place links to Wikidata**: 7,192 of 7,342, so you can join it to much richer data.
- **It covers 228 countries and territories**, with 200 places flagged as national capitals and 2,330 state, provincial and regional capitals.

## Data

- `data/populated-places.csv`: one row per place (7,342), keyed by Natural Earth's `ne_id`, with names, kind of place, capital flags, country, province, latitude and longitude, population estimates, map ranks, time zone and Wikidata and GeoNames IDs.
- `data/place-names.csv`: the name of each place in 25 languages including English, from Arabic to Vietnamese, with two Chinese columns (`zh`, mostly Simplified, and `zh-Hant`, Traditional), one row per place and language (190,892 rows).

To draw a map with fewer labels, keep places with a low `scale_rank` (0 is shown first, 10 last): 1,128 places have a rank of 4 or less.

## Caveats

- **The population figures are old and of mixed dates.** `pop_max` is a metropolitan estimate derived from LandScan, replaced for about 500 of the largest cities by the UN's estimate (Tokyo's 35.7 million is the UN's figure for 2007); a few places have been corrected since with later figures. `pop_min` is the smaller, administrative-area figure. Use them to size labels, not as current data.
- **Not every town is here.** Many small places are left out, and coverage is deliberately uneven; this is not a list of all settlements.
- **Broken province names are repaired.** 39 places, most of them in Vietnam and Azerbaijan, have a province name with lost letters in Natural Earth's file (`Qu?ng Ninh`); `admin1` gives the proper spelling (Quảng Ninh).
- **24 cities mixed up with a namesake are repaired.** Natural Earth gives 23 cities, most of them capitals, the GeoNames number of another place with the same name, and all but Wellington its time zone too: Prague had those of Prague, Oklahoma, and Cardiff those of a suburb in Australia. `geonames_id` and `timezone` now give the right ones, from [GeoNames](https://www.geonames.org/) (CC BY 4.0). Lagos had Athens's time zone. Colombo's population (217,000) is left as it is, but looks like that of Colombo in Brazil.
- **Some time zones are old.** About 70 others differ from GeoNames today, such as Saratov in Russia (an hour behind) and Odesa in Ukraine (still on Crimea's zone).
- **Names and capitals are as of May 2022.** Astana appears as Nur-Sultan, and Burundi's capital as Bujumbura, though it moved to Gitega in 2019.
- **Other source quirks are kept.** Nauru has no place at all. The capital flag marks 200 places, among them Hamilton in Bermuda and two or three each in Bolivia, Ivory Coast and South Africa, while 202 places have the class "Admin-0 capital" (Juba, Yangon and Johannesburg have no flag); two places have `pop_min` above `pop_max`. Natural Earth's -99, 0 or -1 "none" values and empty number fields are written as blanks.
- **Codes are Natural Earth's.** `country_code` is mostly ISO alpha-3 but not always (Kosovo is `KOS`), and borders and capitals follow Natural Earth's default point of view.
- **Left out:** the source's per-city population series (`POP1950` to `POP2050`). Where checked, its values are the UN's World Urbanization Prospects 2007 figures under the wrong years: after 2005 the columns are one step out, because the UN's 2007 estimate sits in `POP2010` (Tokyo 35.7 million), its 2010 figure in `POP2015`, and so on to its 2025 projection in `POP2050`. Also left out: Natural Earth's LandScan area and bounding-box measures and its per-country point-of-view feature classes. All are in the original shapefile in this repository's `archive/`.

## Source and licence

[Natural Earth](https://www.naturalearthdata.com/), [1:10m Populated Places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/), version 5.1.2 (May 2022), from the official download `https://naciscdn.org/naturalearth/10m/cultural/ne_10m_populated_places.zip`, retrieved 12 December 2026 and archived in `archive/`. Coordinates are WGS84.

Licence: public domain. Natural Earth's [terms of use](https://www.naturalearthdata.com/about/terms-of-use/): "All versions of Natural Earth raster + vector map data found on this website are in the public domain. You may use the maps in any manner, including modifying the content and design, electronic dissemination, and offset printing." Credit is not required; Natural Earth suggests "Made with Natural Earth."

Changes made here: shapefile attributes converted to CSV, broken province names repaired, a subset of columns kept and renamed, -99 and empty values written as blanks, and the names in other languages moved to their own table. Natural Earth has not reviewed them.

## Upkeep

Frozen snapshot of version 5.1.2, retrieved 12 December 2026. Natural Earth has no fixed release schedule; `scripts/build.py` rebuilds both CSVs from the archived ZIP.
