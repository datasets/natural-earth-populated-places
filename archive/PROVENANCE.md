# Provenance

Retrieved 12 December 2026 (UTC) with curl, User-Agent `datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)`.

- `ne_10m_populated_places-5.1.2.zip` from https://naciscdn.org/naturalearth/10m/cultural/ne_10m_populated_places.zip. SHA-256 cd149186f03d2603e0410da399b980a4357d0ac32d3a2305a49ed3dffcc41d7b (same as the 10 Dec prep check). VERSION.txt: 5.1.2. HTTP headers in `headers.txt`. 7,342 records, 137 attributes, WGS84 (PRJ).
- `ne_10m_populated_places.README.html`: the layer page, as shipped in the ZIP (selection policy and LandScan method).
- `terms-of-use.html`: https://www.naturalearthdata.com/about/terms-of-use/ ("All versions of Natural Earth raster + vector map data found on this website are in the public domain.").

Why POP1950-POP2050 are left out: for the UN-matched cities they reproduce the UN World Urbanization Prospects 2007 revision but shifted one period from 2010: Tokyo POP2005 35,327 / POP2010 35,676 / POP2015 36,094 / POP2020 36,371 / POP2025 36,399 / POP2050 36,400 (thousands); WUP 2007 gives Tokyo 2005 35,327, 2007 35,676, 2010 36,094, 2015 36,371, 2020 36,399, 2025 36,400. Corroborated by the independent check against UN WUP 2007 Highlights tables A.11-A.12 (https://digitallibrary.un.org/record/3924741/files/2007WUP_Highlights_web.pdf); Mumbai follows the same mapping. Natural Earth's changelog does not document the series.
