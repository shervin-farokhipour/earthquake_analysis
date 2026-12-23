# Coastline source

`coastlines.csv` is generated from `Basemap.coastsegs` with cylindrical projection and crude resolution (`c`). The generating code is in the main notebook and `run_analysis.py`. NaN rows separate segments; they must not be joined across gaps.

Source: basemap-data 2.0.0, whose coastline data derive from GSHHG 2.3.6. The source package identifies this data as LGPL-3.0-or-later; its COPYING and COPYING.LESSER files are included here. This licence concerns the coastline data, independently of the earthquake dataset's source licence.

- https://github.com/matplotlib/basemap/tree/v2.0.0/data/basemap_data
- https://www.soest.hawaii.edu/pwessel/gshhg/

Only coastlines are included; this file is not a country-boundary classification.
