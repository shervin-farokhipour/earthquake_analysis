from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def project_root():
    return Path(__file__).resolve().parents[1]


def save_table(df, name):
    folder = project_root() / 'reports' / 'tables'
    folder.mkdir(parents=True, exist_ok=True)
    df.to_csv(folder / (name + '.csv'), index=False, encoding='utf-8-sig')


def save_plot(name):
    folder = project_root() / 'reports' / 'figures'
    folder.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(folder / (name + '.png'), dpi=160, bbox_inches='tight')
    if 'inline' in plt.get_backend().lower():
        plt.show()
    plt.close('all')


def make_country_lookup(regions):
    """کشور فقط از برچسب قابل شناسایی؛ مناطق مبهم حدس زده نمی‌شوند."""
    import pycountry
    usa = [s.name for s in pycountry.subdivisions.get(country_code='US')]
    canada = [s.name for s in pycountry.subdivisions.get(country_code='CA')]
    names = {}
    for country in pycountry.countries:
        names[country.name.lower()] = country.name
        for field in ['official_name', 'common_name']:
            if hasattr(country, field):
                names[getattr(country, field).lower()] = country.name
    aliases = {'russia': 'Russian Federation', 'iran': 'Iran, Islamic Republic of',
               'taiwan': 'Taiwan, Province of China', 'south korea': 'Korea, Republic of',
               'north korea': "Korea, Democratic People's Republic of", 'turkey': 'Türkiye',
               'laos': "Lao People's Democratic Republic", 'vietnam': 'Viet Nam',
               'venezuela': 'Venezuela, Bolivarian Republic of', 'bolivia': 'Bolivia, Plurinational State of',
               'tanzania': 'Tanzania, United Republic of', 'syria': 'Syrian Arab Republic',
               'czech republic': 'Czechia', 'the bahamas': 'Bahamas', 'uk': 'United Kingdom',
               'usa': 'United States', 'u.s.': 'United States',
               'b.c.': 'Canada', 'timor leste': 'Timor-Leste',
               'u.s. virgin islands': 'Virgin Islands, U.S.',
               'alaska peninsula': 'United States', 'aleutian islands': 'United States',
               'california-nevada border region': 'United States'}
    names.update(aliases)
    rows = []
    for region in sorted(regions):
        country, method = 'Unknown / offshore', 'unresolved'
        if region in ['Puerto Rico', 'Guam', 'American Samoa', 'Northern Mariana Islands', 'United States Minor Outlying Islands']:
            country, method = region, 'territory label'
        elif region in usa or region in ['CA', 'AK', 'HI', 'NV', 'WA', 'OR', 'UT', 'OK', 'TX']:
            country, method = 'United States', 'US state label'
        elif region in canada:
            country, method = 'Canada', 'Canadian province label'
        elif region.lower() in names:
            country, method = names[region.lower()], 'country label'
        elif region.lower().endswith(' region') and region.lower()[:-7] in names:
            country, method = names[region.lower()[:-7]], 'country-region label'
        else:
            # فقط جهت + نام یک ایالت شناخته‌شده؛ عبارت‌های دریایی حدس زده نمی‌شوند.
            for direction in ['northern ', 'southern ', 'central ', 'eastern ', 'western ']:
                if region.lower().startswith(direction):
                    state = region[len(direction):]
                    if state.lower() in [x.lower() for x in usa] and state.lower() != 'georgia':
                        country, method = 'United States', 'direction + US state label'
        rows.append({'region': region, 'country': country, 'mapping_method': method})
    return pd.DataFrame(rows)


def numeric_summary(df, columns):
    result = df[columns].describe().T
    result['median'] = df[columns].median()
    result['variance'] = df[columns].var()
    result['iqr'] = result['75%'] - result['25%']
    result['skewness'] = df[columns].skew()
    result['missing'] = df[columns].isna().sum()
    result['cv_percent'] = 100 * result['std'] / result['mean'].replace(0, np.nan)
    # ضریب تغییرات برای مختصات و بزرگی لگاریتمی تفسیر مناسبی ندارد.
    result.loc[result.index.isin(['latitude', 'longitude', 'magnitude']), 'cv_percent'] = np.nan
    return result.rename_axis('variable').reset_index()


def write_json(data, path):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding='utf-8')
