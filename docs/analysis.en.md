[Back to the project overview](../README.en.md)

# Analysis of recorded earthquakes, 1990–2023

[فارسی](analysis.md) | **English**

[Full analysis and charts](#full-analysis) · [Answers to the questions](#answers) · [Interactive previews](#interactive-previews)

In this project, I look at earthquake magnitudes, which countries and places have more recorded events, and how the number of records changes over time. The analysis uses pandas, NumPy, SciPy, and statistical charts. Each step's code is available in the notebook.

## Where to start

Start with the notebooks to read or present the analysis:

| File | Purpose |
|---|---|
| [Main notebook](../notebooks/earthquake_analysis.ipynb) | Complete analysis, cleaning, questions, and charts |
| [Statistical tests](../notebooks/statistical_tests.ipynb) | The same tests, run step by step without overwriting the main outputs |
| [Database and SQL](../notebooks/database_queries.ipynb) | Reading tables, JOIN, GROUP BY, and filtering in Jupyter |
| [Colab setup](../notebooks/colab_start.ipynb) | Instructions for Colab; an actual cloud run has not been verified |

The statistical and SQL notebooks need the processed data and database. Run `python download_data.py`, then the main notebook or `python run_analysis.py` to create them. `app.py` and `api.py` provide the Streamlit and FastAPI features; they are not needed just to read the analysis.

The main file is **`notebooks/earthquake_analysis.ipynb`**. It includes saved cell outputs and can also be run from the beginning. **`run_analysis.py`** contains the same analysis code for direct execution with Python.

The repository includes code, executed notebooks, tables, and charts. Raw data, Parquet, and SQLite are not tracked in Git. Saved results can be read directly; rerunning the analysis requires `python download_data.py` followed by `python run_analysis.py`. This English README explains the project; notebook comments, generated text, and some output tables remain in Persian. The code examples below are copied unchanged from the main notebook.

## A few results from this dataset

| Item | Result |
|---|---:|
| Raw rows | 3,445,751 |
| Earthquakes after cleaning | 3,344,750 |
| Raw columns | 12 |
| Final columns, including derived features | 24 |
| Actual date range | January 1, 1990 to July 29, 2023, UTC |
| Mean magnitude | About 1.78 |
| Median magnitude | 1.46 |
| Maximum magnitude | 9.1 |

All 12 questions have numerical answers and evidence paths in `reports/tables/question_answers.csv`. The answers also appear in the notebook and app. `reports/report.html` is a report you can read without Python.

The United States has the largest number of records among identified country labels. This depends on recording coverage and is not a ranking of actual earthquake risk. A separate comparison uses a common magnitude threshold of 4.5. A named nearby place also does not mean the event happened within that city's boundaries.

## Install and run on Windows

Python 3.11 is recommended. Extract the complete ZIP first; do not run the project from inside the archive. Open a terminal in the `earthquake_analysis` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python download_data.py
python run_analysis.py
```

If PowerShell blocks activation, use the environment's Python directly:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe download_data.py
.venv\Scripts\python.exe run_analysis.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`.

Open the notebook in VS Code with Jupyter support or in Jupyter, and select this Python environment as the kernel. If Jupyter is not installed:

```text
python -m pip install notebook
python -m notebook
```

Choose **Restart Kernel and Run All**. A full run rebuilds the tables, charts, HTML report, database, and processed file. It leaves the raw file unchanged. Processing several million rows needs more resources than a small classroom exercise.

## Google Colab

**`notebooks/colab_start.ipynb`** contains the setup steps:

1. Download the repository using Code → Download ZIP and put that archive in Google Drive.
2. Open `colab_start.ipynb` in Colab and mount Drive.
3. Set the ZIP path in the relevant cell and extract it under `/content`.
4. Install the libraries. If Colab requests a runtime restart after changing NumPy, restart and run the path setup cell again.
5. Run the analysis, or open the main notebook for reading and execution one cell at a time.

The project uses relative paths and libraries that can be installed in Colab. These instructions are provided, but compatibility has not been confirmed in an actual cloud run. Files under `/content` disappear when the runtime is cleared; copy results to Drive to keep them.

## Streamlit

```text
streamlit run app.py
```

The app has five pages: summary and answers, event exploration, statistical tests, data quality, and charts. Country, year, and magnitude filters apply only to event exploration. That page reads SQLite event details with magnitude at least 4.5; the main summary covers all cleaned earthquakes.

Maps and scatter plots display at most 15,000 points from the filtered result, using a fixed seed. Counts and downloadable tables use the full filtered result. Each section states its scope.

## FastAPI

```text
uvicorn api:app --host 127.0.0.1 --port 8000
```

Interactive API documentation: [localhost:8000/docs](http://127.0.0.1:8000/docs).

| Endpoint | Purpose |
|---|---|
| `/health` | Database readiness |
| `/summary` | Full cleaned count and SQL coverage |
| `/countries` | Country summaries from all cleaned data |
| `/years` | Yearly summaries from all cleaned data |
| `/events` | Events with magnitude at least 4.5, with country, date, and pagination filters |

Example: [Events in Japan with magnitude at least 6](http://127.0.0.1:8000/events?country=Japan&min_magnitude=6&limit=20).

The API is read-only. Inputs are validated and SQL queries are parameterized. The command above starts a local service.

## Database

`data/earthquakes.sqlite` can be opened without installing MySQL. SQLite keeps local and Colab setup simple. Queries use SELECT, JOIN, and GROUP BY.

| Table | Scope and keys |
|---|---|
| `countries` | Country or territory and `country_id` |
| `locations` | Region and its country foreign key |
| `events` | 198,484 events with magnitude at least 4.5; location foreign key |
| `country_totals` | All 3,344,750 cleaned earthquakes, including unknown country labels |
| `yearly_totals` | All cleaned earthquakes grouped by year |

Details of smaller earthquakes are not duplicated in SQL, to keep the database compact. The complete cleaned dataset is in `data/processed/earthquakes.parquet`. There is no actual many-to-many relationship, so no artificial junction table is added. `event_id` is an internal project identifier. Example queries are in `sql/examples.sql`.

## What cleaning changed

- Removed 16,869 exact duplicate rows.
- Excluded 83,522 events not labeled as earthquakes.
- Excluded 610 magnitude values exactly equal to `-9.99` as suspected invalid values. This is an explicit project decision.
- Kept other negative magnitudes and negative depths instead of deleting them automatically.
- Flagged 30 remaining extreme negative magnitudes (`-9` and `-5`) that still need confirmation from the original source. A separate table compares statistics with and without magnitudes below `-3`. This is a sensitivity threshold, not a physical limit.
- Flagged outliers using IQR without removing large or deep events just because they are unusual.
- Assigned countries from text labels. Ambiguous and offshore labels were not guessed; about 2.28% remained unknown.
- Did not fill missing physical measurements with invented averages. If replacement input lacks essential values, removal reasons are recorded.

Country mappings, unresolved regions, data quality summaries, and removal counts are in `reports/tables`. The raw column `magnitudo` is renamed to `magnitude` in the analysis.

## Statistical tests

The analysis includes one-sample t, Welch and classical independent t, paired t, ANOVA, Mann–Whitney, Wilcoxon, two-sample KS, chi-square independence and goodness of fit, Pearson, Shapiro, and Levene. Q–Q plots and supporting charts are included too.

Paired comparisons match country means by **the same year**, not by arbitrary row order. Event comparisons use fixed samples of up to 1,000 records per country from the common comparison period. The output records the null and alternative hypotheses, sample sizes, statistics, p-values, and Bonferroni-adjusted decisions.

Some groups do not meet normality and equal-variance assumptions. Classical Student and ANOVA results are conditional comparisons rather than the primary results. Aftershocks and temporal structure also mean independence of events and years is not guaranteed. All inference is exploratory.

Methods that do not fit the data have reasons recorded: a Z test for a mean needs a known population standard deviation; a true A/B experiment needs random intervention; and a standard one-sample KS reference needs a distribution with parameters specified in advance.

## Charts

The project produces 31 analytical PNG files, including histograms, KDE, horizontal and vertical bars, pie charts, lines, cumulative counts, moving averages, box plots, violin plots, scatter plots, two-dimensional density, ECDF, heatmaps, a pair plot, Q–Q plots, Basemap maps, and statistical-test figures. Some files contain multiple panels.

Three interactive charts show yearly trends, a world map, and a 3D scatter plot directly inside notebook section 8.8. Standalone browser copies are also saved in `reports/interactive` and work offline. The interactive map uses longitude, latitude, and local Basemap coastline data rather than fetching map files from the internet. Two static Basemap maps are also included. Candlesticks, ROC curves, and confusion matrices do not fit this analysis. Charts have titles and units, with explanations below and in the notebook.

## Project folders

```text
earthquake_analysis/
  README.md               Persian project documentation
  README.en.md            English project documentation
  notebooks/              Main analysis, statistical tests, SQL, and Colab setup
  src/helpers.py          Shared helper functions
  src/maps.py             Offline interactive map
  src/report.py           HTML report from the current run
  data/raw/               Compressed raw data
  data/maps/              Local coastline data
  data/processed/         Complete cleaned data
  data/earthquakes.sqlite  Analysis database
  data/source_manifest.json
  reports/tables/         Statistics, quality, tests, and answers
  reports/figures/        PNG charts
  reports/interactive/    Interactive HTML charts and previews
  reports/report.html     Report readable without Python
  sql/examples.sql
  tests/
  app.py
  api.py
  run_analysis.py
  download_data.py
  verify_outputs.py
  requirements.txt
```

## Data source and GitHub publishing

The original source is [Kaggle — Alessandro Lo Bello](https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-earthquake-dataset-from-1990-2023), listed under CC0. The bundled data was obtained as six files from a [public split copy](https://github.com/mrchzrbd/Earthquake-Prediction/tree/59c2ec047480e01fb45dfa8a3a76b43576d8e6c1/Dataset). That repository identifies the same Kaggle dataset as its source. Its code and prediction models are not part of this project.

The manifest records fixed links, sizes, and SHA-256 values for each part. Byte-for-byte equality with a direct Kaggle download has not been confirmed. `download_data.py` checks the hashes of this fixed copy when downloading again.

Large data files, the database, and heavy outputs are excluded by `.gitignore`. Publish the code, notebooks, both README files, and lightweight outputs to a normal GitHub repository; use the download script to retrieve the data.

Definitions and methods:

- [USGS — Catalog field definitions](https://earthquake.usgs.gov/data/comcat/data-eventterms.php/)
- [USGS — Methods and negative magnitudes](https://www.usgs.gov/science/faqs/methods-and-analysis)
- [SciPy — Wilcoxon](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html)
- [SciPy — KS](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kstest.html)
- [Basemap — Mapping examples](https://matplotlib.org/basemap/stable/users/examples.html)

Magnitude scale type is not provided as a separate field, so the values are not all labeled as Richter or Mw. The tsunami flag does not confirm that a tsunami occurred. This project analyzes recorded events; it does not predict earthquakes or provide a definitive hazard map.

<!-- FULL_ANALYSIS -->

<a id="full-analysis"></a>
## Full analysis and charts

This section explains the notebook steps and displays all 31 saved analytical figures alongside the relevant code. Expand a code section to see the original notebook cell. The answers come from the bundled dataset version.

- [Answers to all 12 questions](#answers)
- [Analysis steps and code](#steps)
- [Interactive charts and previews](#interactive-previews)
- [Output tables](#output-tables)

Both README files and the interactive previews describe the bundled version. If you change the data or code, use the rerun notebook and rebuilt HTML report for the new results, and update the README figures and numbers accordingly.

<a id="answers"></a>
### Answers to the questions

#### Q01 — How many events and what period does the dataset cover?

The raw file had 3,445,751 rows. After the documented cleaning steps, 3,344,750 earthquakes remained, from 1990-01-01 00:22:33.990000+00:00 to 2023-07-29 11:08:57.884000+00:00. The boundary years are excluded from the main comparison period.

[Evidence table](../reports/tables/yearly.csv) · [Chart](../reports/figures/07_yearly_trends.png)

#### Q02 — What were the earthquake magnitudes?

Mean magnitude was 1.780 and median magnitude was 1.460. These are recorded magnitudes, not measures of damage intensity.

[Evidence table](../reports/tables/descriptive_statistics.csv) · [Chart](../reports/figures/04_magnitude_histogram.png)

#### Q03 — Where and when was the largest recorded event?

The highest magnitude in this file is 9.10: the 2004 Sumatra – Andaman Islands Earthquake at 2004-12-26 00:58:53.450000+00:00. The largest-events table also allows inspection of ties.

[Evidence table](../reports/tables/largest_events.csv) · [Chart](../reports/figures/18_large_earthquake_map.png)

#### Q04 — Which country had the most records?

Among identified labels, the United States ranked first with 2,699,187 events. Country is unknown for 2.28% of events. A separate table uses the common magnitude threshold of 4.5.

[Evidence table](../reports/tables/countries.csv) · [Chart](../reports/figures/05_country_counts.png)

#### Q05 — Which named nearby place had the most associated events?

Cobb, California ranked first with 231,215 associated events. This is not a count of events within city boundaries.

[Evidence table](../reports/tables/nearby_places.csv) · [Chart](../reports/figures/06_nearby_places.png)

#### Q06 — How did recorded counts change across years?

In the all-magnitude yearly table, 2020 had the most records: 171,490. Without checking recording coverage, a change in counts does not establish a real increase in earthquake occurrence.

[Evidence table](../reports/tables/yearly.csv) · [Chart](../reports/figures/07_yearly_trends.png)

#### Q07 — Which month had the highest recorded daily rate?

In the comparison period, March ranked highest with 17.885 events per day. This does not establish a seasonal cause of earthquakes.

[Evidence table](../reports/tables/monthly.csv) · [Chart](../reports/figures/08_monthly_rates.png)

#### Q08 — How did magnitudes differ between countries?

Mean magnitudes in the comparison data were Chile: 4.863, Indonesia: 4.847, and Japan: 4.820. Assumptions and p-values are recorded in the statistical results; interpretation is exploratory.

[Evidence table](../reports/tables/country_comparison.csv) · [Chart](../reports/figures/14_country_magnitude_boxplot.png)

#### Q09 — At what depths did most earthquakes occur?

The shallow group, depth at most 70 km, had the most events: 3,058,777. Median depth was 7.997 km.

[Evidence table](../reports/tables/depth_groups.csv) · [Chart](../reports/figures/11_depth_and_scatter.png)

#### Q10 — Are depth and magnitude related?

Pearson correlation across all available pairs was 0.3596. In the statistical sample restricted to magnitude at least 4.5 and the interior years, it was 0.0069. These calculations cover different populations, showing sensitivity to data selection. Correlation does not establish causation.

[Evidence table](../reports/tables/correlation.csv) · [Chart](../reports/figures/12_correlation_heatmap.png)

#### Q11 — How did magnitude differ across depth groups?

Mean magnitudes were 1.678 for shallow events (at most 70 km), 2.712 for intermediate events (over 70 to 300 km), and 4.343 for deep events (over 300 km). This is a descriptive comparison with unequal group sizes.

[Evidence table](../reports/tables/depth_groups.csv) · [Chart](../reports/figures/13_depth_group_comparison.png)

#### Q12 — Which country had the highest share of large events?

Among groups with at least 100 comparison events, Panama ranked first with 7.71% having magnitude at least 6. The denominator is all events with magnitude at least 4.5 in the same comparison period.

[Evidence table](../reports/tables/strong_event_share.csv) · [Chart](../reports/figures/15_strong_event_share.png)

<a id="steps"></a>
### Analysis steps, explanations, and code

This is a data analysis course project. I start with data quality, then examine magnitudes, locations, and changes in recording over time. The raw `magnitudo` field is a magnitude measure; it does not by itself give felt intensity, damage, or predictions.

The original source is [Kaggle](https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-earthquake-dataset-from-1990-2023). The package uses the public split copy documented in `data/source_manifest.json`; equality with a direct Kaggle download remains unverified.

The workflow is loading, understanding the data, cleaning, location mapping and database creation, descriptive statistics, questions and charts, relevant tests, and conclusions. The analysis covers the full data; sampling is limited to specified charts and tests.

#### Questions and how they are answered

| Question | Columns | Method | Chart | What it tells us |
|---|---|---|---|---|
| Q01: Count and period? | date, event_id | Count and minimum/maximum dates | Yearly trend | File size and time coverage |
| Q02: Magnitudes? | magnitude | Mean, median, distribution | Histogram | Typical values and spread |
| Q03: Largest event? | magnitude, date, place | Sorting and nlargest | Large-event map | Location and time of the maximum |
| Q04: Country with most records? | country, magnitude, year | Grouped counts in two scopes | Horizontal bars | Recording ranks, subject to coverage |
| Q05: Most named nearby place? | place, region, country | Text extraction and groupby | Horizontal bars | Named place, not city boundaries |
| Q06: Changes across years? | year, magnitude | Yearly counts and means | Lines | Catalog trends |
| Q07: Highest monthly rate? | month, date | Counts divided by days | Bars | Monthly recorded daily rates |
| Q08: Country magnitude differences? | country, magnitude | Group statistics and relevant tests | Box plot | Observed differences and limitations |
| Q09: Typical depth? | depth, depth_group | Median and grouped counts | Histogram | Depth distribution |
| Q10: Depth–magnitude relationship? | depth, magnitude | Correlation and Pearson test | Scatter and heatmap | Direction and size of association |
| Q11: Magnitude by depth group? | depth_group, magnitude | Group means and medians | Box and violin plots | Descriptive comparison |
| Q12: Share of large events? | country, strong, magnitude | Count ratio with a defined denominator | Horizontal bars | Share with magnitude at least 6 among events of at least 4.5 |

#### 1. Libraries and paths

Paths are relative so the project can run on another computer. A fixed sampling seed makes the samples reproducible. Chart titles are in English; comments and generated explanations in the original code remain in Persian.

<details>
<summary>Code for this step — cell 2</summary>

```python
from pathlib import Path
import sys
import json
import sqlite3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from scipy import stats
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from IPython.display import display, Markdown, Image
from IPython import get_ipython
if get_ipython() is not None:
    get_ipython().run_line_magic('matplotlib', 'inline')

ROOT = Path.cwd()
if ROOT.name == 'notebooks':
    ROOT = ROOT.parent
if not (ROOT / 'src').exists():
    raise FileNotFoundError('نوت‌بوک را از پوشه پروژه یا پوشه notebooks اجرا کن.')
sys.path.insert(0, str(ROOT))
from src.helpers import save_table, save_plot, make_country_lookup, numeric_summary, write_json
from src.maps import interactive_map
from src.report import create_report

SEED = 42
np.random.seed(SEED)
sns.set_theme(style='whitegrid', palette='colorblind')
plt.rcParams.update({'figure.figsize': (11, 5), 'font.size': 11})
for folder in ['reports/tables', 'reports/figures', 'reports/interactive', 'data/processed', 'data/maps']:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)
```

</details>

#### 2. Loading the data

The raw file is kept unchanged. I inspect the number of rows and the first records after loading. `df_raw` holds the original data and changes are made to `df`. pandas reads the compressed CSV directly.

<details>
<summary>Code for this step — cell 4</summary>

```python
raw_path = ROOT / 'data/raw/earthquakes.csv.gz'
if not raw_path.exists():
    raise FileNotFoundError('فایل داده نیست. اول python download_data.py را اجرا کن یا بسته کامل پروژه را باز کن.')
df_raw = pd.read_csv(raw_path, dtype={'status': 'category', 'data_type': 'category', 'state': 'category'})
df_raw.columns = df_raw.columns.str.strip().str.lower()
print('Rows and columns:', df_raw.shape)
display(df_raw.head())
df_raw.info(memory_usage='deep')
df = df_raw.copy()
```

</details>

#### 3. Understanding columns and initial quality

Each row is a recorded seismic event; not every record is necessarily a natural earthquake. Time is measured in milliseconds since the Unix epoch, and date analysis uses UTC. `state` is not always a country, and `place` may describe a nearby named location.

The `tsunami` flag does not prove a tsunami occurred. The `significance` score is partly based on magnitude, so their correlation is not an independent discovery or proof of causation. See [USGS field definitions](https://earthquake.usgs.gov/data/comcat/data-eventterms.php/).

<details>
<summary>Code for this step — cell 6</summary>

```python
dictionary = pd.DataFrame([
    ['time', 'زمان', 'گسسته؛ میلی‌ثانیه از Unix'],
    ['date', 'تاریخ رخداد', 'زمانی؛ UTC'],
    ['place', 'توضیح مکان', 'متنی؛ شهر قطعی نیست'],
    ['state', 'برچسب منطقه', 'اسمی؛ کشور یا ایالت یا منطقه'],
    ['status', 'وضعیت بازبینی', 'اسمی'],
    ['data_type', 'نوع رخداد', 'اسمی'],
    ['tsunami', 'فلگ اطلاع‌رسانی سونامی', 'دودویی؛ وقوع واقعی سونامی نیست'],
    ['significance', 'امتیاز اهمیت', 'عددی گسسته؛ امتیاز ترکیبی'],
    ['magnitudo', 'بزرگی ثبت‌شده', 'عددی پیوسته با دقت محدود؛ نوع مقیاس در فایل نیست'],
    ['depth', 'عمق', 'عددی پیوسته؛ کیلومتر نسبت به سطح مرجع'],
    ['longitude', 'طول جغرافیایی', 'عددی پیوسته؛ درجه'],
    ['latitude', 'عرض جغرافیایی', 'عددی پیوسته؛ درجه'],
], columns=['column', 'meaning', 'type_and_unit'])
display(dictionary)
save_table(dictionary, 'data_dictionary')
quality_before = pd.DataFrame({'dtype': df_raw.dtypes.astype(str),
    'missing': df_raw.isna().sum(), 'missing_percent': df_raw.isna().mean()*100,
    'unique': df_raw.nunique()}).rename_axis('column').reset_index()
display(quality_before)
save_table(quality_before, 'quality_before')
display(df_raw.describe(include='all').T)
print('Exact duplicate rows:', df_raw.duplicated().sum())
display(df_raw['data_type'].value_counts(dropna=False))
```

</details>

**Output from this step:**

| column | meaning | type_and_unit |
| --- | --- | --- |
| time | Time | Discrete; milliseconds since Unix epoch |
| date | Event date | Temporal; UTC |
| place | Place description | Text; not necessarily a city |
| state | Region label | Nominal; country, state, or region |
| status | Review status | Nominal |
| data_type | Event type | Nominal |
| tsunami | Tsunami notification flag | Binary; does not confirm a tsunami |
| significance | Significance score | Discrete numeric; composite score |
| magnitudo | Recorded magnitude | Continuous numeric with limited precision; scale type not supplied |
| depth | Depth | Continuous numeric; km relative to reference surface |
| longitude | Longitude | Continuous numeric; degrees |
| latitude | Latitude | Continuous numeric; degrees |

[Complete table](../reports/tables/data_dictionary.csv)

##### 3.1. Initial missing values

This chart counts missing values in each column. A column with no missing values can still contain invalid values.

<details>
<summary>Code for this step — cell 8</summary>

```python
quality_before.set_index('column')['missing_percent'].plot(kind='bar', color='#0f766e')
plt.title('Missing values before cleaning')
plt.ylabel('Missing (%)')
plt.xlabel('Column')
plt.ylim(0,max(1,quality_before['missing_percent'].max()*1.1))
if quality_before['missing'].sum()==0:
    plt.text(.5,.5,'No explicit missing cells; suspicious numeric codes checked separately',
             transform=plt.gca().transAxes,ha='center',wrap=True)
save_plot('01_missing_before')
```

</details>

![Missing before](../reports/figures/01_missing_before.png)

[Open the full-size image](../reports/figures/01_missing_before.png)

#### 4. Cleaning and recording the reasons

I first convert data types and dates. Only exact duplicates are removed. Without the original catalog identifier, similar records are not enough to establish duplication. Non-earthquake event types are excluded.

Magnitude exactly equal to `-9.99` is excluded as a suspected invalid value, with its count reported. Other negative magnitudes remain: small earthquakes can have negative magnitudes. Negative depths also remain because they depend on the reference surface. See [USGS methods](https://www.usgs.gov/science/faqs/methods-and-analysis).

Missing magnitude, coordinates, or dates are not replaced with invented values; such records are excluded from the main analysis. Missing depth or flag values, if present, remain missing and are excluded only from the relevant calculations.

<details>
<summary>Code for this step — cell 10</summary>

```python
cleaning_log = []
def keep_rows(frame, mask, reason):
    before = len(frame)
    cleaned = frame.loc[mask].copy()
    cleaning_log.append({'reason': reason, 'before': before, 'removed': before-len(cleaned), 'after': len(cleaned)})
    return cleaned

df = keep_rows(df, ~df.duplicated(), 'حذف سطرهای کاملاً تکراری')
df = df.rename(columns={'magnitudo': 'magnitude', 'state': 'region'})
for col in ['time', 'magnitude', 'depth', 'latitude', 'longitude', 'significance', 'tsunami']:
    df[col] = pd.to_numeric(df[col], errors='coerce')
    df[col] = df[col].replace([np.inf, -np.inf], np.nan)
date_from_text = pd.to_datetime(df['date'], errors='coerce', utc=True, format='mixed')
date_from_time = pd.to_datetime(df['time'], unit='ms', errors='coerce', utc=True)
time_conflicts = ((date_from_text-date_from_time).abs() > pd.Timedelta(seconds=1)).sum()
print('Conflicting date/time records (>1 second):', time_conflicts)
df['date'] = date_from_time.fillna(date_from_text)
for col in ['place', 'region', 'status', 'data_type']:
    df[col] = df[col].astype('string').str.strip().fillna('Unknown')
    df.loc[df[col].eq(''), col] = 'Unknown'
df['data_type'] = df['data_type'].str.lower()
df['status'] = df['status'].str.lower()
raw_types = df['data_type'].value_counts().rename_axis('data_type').reset_index(name='count')
save_table(raw_types, 'event_types_before_filter')
df = keep_rows(df, df['data_type'].eq('earthquake'), 'نگه‌داشتن رخدادهای برچسب‌خورده earthquake')
df = keep_rows(df, ~df['magnitude'].eq(-9.99), 'کنار گذاشتن بزرگی مشکوک -9.99؛ تصمیم مستند پروژه')
df = keep_rows(df, df[['date','magnitude','latitude','longitude']].notna().all(axis=1), 'حذف مقدار مفقود در ستون‌های ضروری')
df = keep_rows(df, df['latitude'].between(-90,90) & df['longitude'].between(-180,180), 'حذف مختصات خارج از بازه معتبر')
df = df.sort_values('date').reset_index(drop=True)
df['event_id'] = np.arange(1, len(df)+1)
df['year'] = df['date'].dt.year.astype('int16')
df['month'] = df['date'].dt.month.astype('int8')
df['hour'] = df['date'].dt.hour.astype('int8')
df['strong'] = (df['magnitude'] >= 6).astype('int8')
df['depth_group'] = pd.cut(df['depth'], [-np.inf,70,300,np.inf], labels=['Shallow <=70','Intermediate 70-300','Deep >300'])
df['magnitude_group'] = pd.cut(df['magnitude'], [-np.inf,2,4,5,6,7,8,np.inf],
    labels=['<2','2-4','4-5','5-6','6-7','7-8','>=8'], right=False)
display(pd.DataFrame(cleaning_log))
save_table(pd.DataFrame(cleaning_log), 'cleaning_log')
print('Negative depths retained:', df['depth'].lt(0).sum())
print('Negative magnitudes retained:', df['magnitude'].lt(0).sum())
print('Potential repeated event signatures retained:', df.duplicated(['date','latitude','longitude','depth','magnitude']).sum())
```

</details>

**Output from this step:**

| reason | before | removed | after |
| --- | --- | --- | --- |
| Remove exact duplicate rows | 3445751 | 16869 | 3428882 |
| Keep events labeled earthquake | 3428882 | 83522 | 3345360 |
| Exclude suspected invalid magnitude -9.99; documented project decision | 3345360 | 610 | 3344750 |
| Remove missing essential values | 3344750 | 0 | 3344750 |
| Remove coordinates outside valid ranges | 3344750 | 0 | 3344750 |

[Complete table](../reports/tables/cleaning_log.csv)

##### 4.1. Reviewing outliers with IQR

IQR flags unusual values. A large or deep earthquake is not removed only because it is far from the rest of the data; it may be one of the most relevant records.

<details>
<summary>Code for this step — cell 12</summary>

```python
outlier_rows = []
for col in ['magnitude','depth','significance']:
    q1, q3 = df[col].quantile([.25,.75])
    iqr = q3-q1
    lower, upper = q1-1.5*iqr, q3+1.5*iqr
    mask = (df[col]<lower) | (df[col]>upper)
    outlier_rows.append({'column':col,'q1':q1,'q3':q3,'iqr':iqr,'lower':lower,'upper':upper,
        'flagged':int(mask.sum()),'action':'نگه‌داشتن؛ پرت آماری الزاماً خطا نیست'})
outliers = pd.DataFrame(outlier_rows)
display(outliers)
save_table(outliers, 'outlier_review')
suspect=df.loc[df['magnitude'].lt(-3),['date','magnitude','place','status']]
save_table(suspect,'unresolved_extreme_magnitudes')
sensitivity=pd.DataFrame([
    {'scope':'main: -9.99 removed, other negatives retained','rows':len(df),'mean_magnitude':df['magnitude'].mean(),'median_magnitude':df['magnitude'].median()},
    {'scope':'sensitivity only: also omit magnitude < -3','rows':int(df['magnitude'].ge(-3).sum()),'mean_magnitude':df.loc[df['magnitude'].ge(-3),'magnitude'].mean(),'median_magnitude':df.loc[df['magnitude'].ge(-3),'magnitude'].median()}
])
save_table(sensitivity,'magnitude_sensitivity')
print('Extremely negative records needing source verification:',len(suspect))
display(sensitivity)
fig, axes = plt.subplots(1,3,figsize=(15,4))
for ax,col in zip(axes,['magnitude','depth','significance']):
    ax.boxplot(df[col].dropna(), vert=True)
    ax.set_title(col)
    ax.set_ylabel('km' if col=='depth' else col)
save_plot('02_boxplots_outliers')
```

</details>

**Output from this step:**

| column | q1 | q3 | iqr | flagged | action |
| --- | --- | --- | --- | --- | --- |
| magnitude | 0.9 | 2.3 | 1.4 | 242735 | Keep; a statistical outlier is not necessarily an error |
| depth | 3.44 | 16.731 | 13.291 | 479632 | Keep; a statistical outlier is not necessarily an error |
| significance | 12.0 | 81.0 | 69 | 456512 | Keep; a statistical outlier is not necessarily an error |

[Complete table](../reports/tables/outlier_review.csv)

![Boxplots outliers](../reports/figures/02_boxplots_outliers.png)

[Open the full-size image](../reports/figures/02_boxplots_outliers.png)

The remaining extreme negative magnitudes are recorded separately: 29 values of `-9` and one of `-5`. Without original identifiers to confirm them, they are not described as definitely valid earthquakes. They remain in the main analysis, with a sensitivity table excluding magnitudes below `-3`. This threshold is for comparison only, not a physical magnitude boundary.

#### 5. Country labels and nearby places

A mapping table standardizes country and state labels. These assignments come from catalog text, not a precise geographic boundary lookup or a measure of national risk. Territories keep their own names. Unresolved and offshore labels are reported separately.

For text such as `12 km NNW of ...`, I extract the nearby named place. The result is a count associated with that place, not a count inside its city limits. The mapping is saved for inspection.

<details>
<summary>Code for this step — cell 14</summary>

```python
lookup = make_country_lookup(df['region'].unique())
# Georgia هم نام کشوره و هم ایالت؛ بدون بررسی جدا حدس نمی‌زنم.
lookup.loc[lookup['region'].eq('Georgia'), ['country','mapping_method']] = ['Unknown / offshore','ambiguous Georgia label']
df = df.merge(lookup, on='region', how='left', validate='many_to_one')
save_table(lookup, 'country_mapping')
df['nearby_place'] = df['place'].str.replace(r'^\d+(?:\.\d+)?\s*km\s+[A-Za-z]+\s+of\s+', '', regex=True)
df['nearby_place'] = df['nearby_place'].str.split(',').str[0].str.strip()
df['city_candidate'] = df['place'].str.contains(r'^\d+(?:\.\d+)?\s*km\s+[A-Za-z]+\s+of\s+', regex=True, na=False)
unresolved = df.loc[df['country'].eq('Unknown / offshore'), 'region'].value_counts().rename_axis('region').reset_index(name='count')
save_table(unresolved, 'unresolved_regions')
print('Unresolved/offshore country labels (%):', round(df['country'].eq('Unknown / offshore').mean()*100,2))
display(unresolved.head(10))
for col in ['country','region','status','mapping_method','data_type']:
    df[col] = df[col].astype('category')
```

</details>

#### 6. Database and table relationships

SQLite runs on Windows and Colab without a separate database server. SELECT, JOIN, and GROUP BY are used to read and aggregate the data. A country has multiple locations, and a location has multiple events. No artificial many-to-many relation is introduced.

To keep SQL compact, `events` stores details only for magnitude at least 4.5 across the file's full period. `country_totals` and `yearly_totals` cover every cleaned earthquake. The raw CSV and cleaned Parquet retain the complete data.

`locations.country_id` references `countries.country_id`, and `events.location_id` references `locations.location_id`. `event_id` is a project identifier, not the official catalog ID.

<details>
<summary>Code for this step — cell 16</summary>

```python
countries = df[['country']].drop_duplicates().sort_values('country').reset_index(drop=True)
countries['country_id'] = np.arange(1,len(countries)+1)
locations = lookup.merge(countries, on='country', validate='many_to_one')
locations['location_id'] = np.arange(1,len(locations)+1)
df = df.merge(locations[['region','location_id']], on='region', validate='many_to_one')
db_path = ROOT / 'data/earthquakes.sqlite'
connection = sqlite3.connect(db_path)
connection.execute('PRAGMA foreign_keys=ON')
connection.executescript("""
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS locations;
DROP TABLE IF EXISTS countries;
CREATE TABLE countries(country_id INTEGER PRIMARY KEY, country TEXT NOT NULL UNIQUE);
CREATE TABLE locations(location_id INTEGER PRIMARY KEY, region TEXT NOT NULL UNIQUE,
 country_id INTEGER NOT NULL REFERENCES countries(country_id));
CREATE TABLE events(event_id INTEGER PRIMARY KEY, location_id INTEGER NOT NULL REFERENCES locations(location_id),
 date TEXT NOT NULL, year INTEGER, month INTEGER, magnitude REAL, depth REAL,
 latitude REAL, longitude REAL, nearby_place TEXT, strong INTEGER, tsunami INTEGER);
""")
countries[['country_id','country']].to_sql('countries',connection,index=False,if_exists='append')
locations[['location_id','region','country_id']].to_sql('locations',connection,index=False,if_exists='append')
event_columns = ['event_id','location_id','date','year','month','magnitude','depth','latitude','longitude','nearby_place','strong','tsunami']
events = df.loc[df['magnitude'].ge(4.5),event_columns].copy()
sql_event_count = len(events)
events['date'] = events['date'].astype(str)
events.to_sql('events',connection,index=False,if_exists='append',chunksize=10000)
connection.executescript('CREATE INDEX idx_events_year ON events(year); CREATE INDEX idx_events_location ON events(location_id); CREATE INDEX idx_events_mag ON events(magnitude);')
sql_countries = pd.read_sql_query("""
 SELECT c.country, COUNT(*) AS count, AVG(e.magnitude) AS mean_magnitude
 FROM events e JOIN locations l ON e.location_id=l.location_id
 JOIN countries c ON l.country_id=c.country_id
 GROUP BY c.country ORDER BY count DESC
""",connection)
assert pd.read_sql_query('SELECT COUNT(*) AS n FROM events',connection).iloc[0,0] == sql_event_count
assert connection.execute('PRAGMA foreign_key_check').fetchall() == []
connection.close()
del events
display(sql_countries.head(10))
save_table(sql_countries, 'sql_country_summary')
print('SQL event details scope: M >= 4.5; rows:', sql_event_count)
```

</details>

#### 7. Descriptive statistics, skewness, and scaling

I compare means, medians, quartiles, ranges, variances, standard deviations, and IQR. The coefficient of variation is not useful for coordinates or means close to zero. It is left blank for logarithmic magnitude and coordinates. Its interpretation for depth also depends on the reference surface.

The sum of earthquake magnitudes is not total energy. Where totals are needed, I count events. Log transformations and scaling help compare distribution shapes and do not replace the original values.

<details>
<summary>Code for this step — cell 18</summary>

```python
numeric_cols = ['magnitude','depth','significance','latitude','longitude']
summary = numeric_summary(df,numeric_cols)
summary['shape'] = np.select([summary['skewness']>.5,summary['skewness']<-.5],['right-skewed','left-skewed'],default='approximately symmetric')
display(summary)
save_table(summary, 'descriptive_statistics')
covariance = df[numeric_cols].cov()
correlation = df[numeric_cols].corr()
save_table(covariance.rename_axis('variable').reset_index(),'covariance')
save_table(correlation.rename_axis('variable').reset_index(),'correlation')
plot_sample = df.sample(n=min(20000,len(df)),random_state=SEED).copy()
scaling_sample = plot_sample[['magnitude','depth']].dropna().copy()
scaled = pd.DataFrame(StandardScaler().fit_transform(scaling_sample),columns=['magnitude_z','depth_z'])
minmax = pd.DataFrame(MinMaxScaler().fit_transform(scaling_sample),columns=['magnitude_01','depth_01'])
save_table(pd.concat([scaling_sample.reset_index(drop=True),scaled,minmax],axis=1),'scaling_example')
display(scaled.describe())
fig,axes=plt.subplots(1,2,figsize=(13,4))
axes[0].hist(df['depth'].dropna(),bins=70,color='#0f766e')
axes[0].set(title='Depth in original units',xlabel='Depth (km)',ylabel='Count')
nonnegative_depth = df.loc[df['depth'].ge(0),'depth'].dropna()
axes[1].hist(np.log1p(nonnegative_depth),bins=70,color='#e07a36')
axes[1].set(title='Log1p depth (nonnegative only)',xlabel='log(1 + depth)',ylabel='Count')
save_plot('03_depth_transform')
```

</details>

**Output from this step:**

| variable | mean | median | std | iqr | skewness |
| --- | --- | --- | --- | --- | --- |
| magnitude | 1.78019 | 1.46 | 1.29339 | 1.4 | 0.98247 |
| depth | 23.4234 | 7.997 | 55.4107 | 13.291 | 6.61065 |
| significance | 74.7175 | 33 | 102.621 | 69 | 2.23855 |
| latitude | 37.2808 | 37.8593 | 20.5526 | 13.6855 | -1.60907 |
| longitude | -100.701 | -118.947 | 77.8271 | 30.8242 | 2.292 |

[Complete table](../reports/tables/descriptive_statistics.csv)

![Depth transform](../reports/figures/03_depth_transform.png)

[Open the full-size image](../reports/figures/03_depth_transform.png)

#### 8. Questions and summary tables

The first and last years are conservatively excluded from the main comparison because coverage may be incomplete. The common comparison period is 1991–2022, with a magnitude threshold of 4.5 for the comparison subset. This reduces the influence of differences in small-event recording but does not establish catalog completeness.

Summary tables use all cleaned records relevant to their stated scope. Some charts use fixed samples for display.

<details>
<summary>Code for this step — cell 20</summary>

```python
yearly = df.groupby('year',observed=True).agg(count=('event_id','size'),mean_magnitude=('magnitude','mean'),
    median_magnitude=('magnitude','median'),max_magnitude=('magnitude','max'),strong_count=('strong','sum')).reset_index()
first_year,last_year = int(df['year'].min()),int(df['year'].max())
comparison = df[df['year'].between(first_year+1,last_year-1) & df['magnitude'].ge(4.5)].copy()
known = df[~df['country'].eq('Unknown / offshore')]
country_stats = known.groupby('country',observed=True).agg(count=('event_id','size'),mean_magnitude=('magnitude','mean'),
    median_magnitude=('magnitude','median'),max_magnitude=('magnitude','max'),strong_count=('strong','sum')).sort_values('count',ascending=False).reset_index()
country_stats['strong_percent'] = 100*country_stats['strong_count']/country_stats['count']
country_comparison = comparison[~comparison['country'].eq('Unknown / offshore')].groupby('country',observed=True).agg(
    count=('event_id','size'),mean_magnitude=('magnitude','mean'),strong_count=('strong','sum')).reset_index()
country_comparison['strong_percent'] = 100*country_comparison['strong_count']/country_comparison['count']
country_comparison = country_comparison.sort_values('count',ascending=False)
nearby = df[df['city_candidate'] & ~df['country'].eq('Unknown / offshore')].groupby(['nearby_place','region','country'],observed=True).size().reset_index(name='count').sort_values('count',ascending=False)
monthly = comparison.groupby('month',observed=True).size().reindex(range(1,13),fill_value=0).rename('count').reset_index()
calendar = pd.date_range(f'{first_year+1}-01-01',f'{last_year-1}-12-31',freq='D')
monthly['observed_calendar_days'] = pd.Series(calendar.month).value_counts().sort_index().values
monthly['events_per_day'] = monthly['count']/monthly['observed_calendar_days']
top_events = df.nlargest(20,'magnitude')[['date','magnitude','depth','place','country']]
depth_stats = df.groupby('depth_group',observed=True).agg(count=('event_id','size'),mean_magnitude=('magnitude','mean'),median_magnitude=('magnitude','median')).reset_index()
for name,table in [('yearly',yearly),('countries',country_stats),('country_comparison',country_comparison),('nearby_places',nearby),('monthly',monthly),('largest_events',top_events),('depth_groups',depth_stats)]:
    save_table(table,name)
connection=sqlite3.connect(db_path)
df.groupby('country',observed=True).agg(count=('event_id','size'),mean_magnitude=('magnitude','mean'),strong_count=('strong','sum')).reset_index().to_sql('country_totals',connection,index=False,if_exists='replace')
yearly.to_sql('yearly_totals',connection,index=False,if_exists='replace')
connection.close()
display(country_stats.head(10))
display(top_events.head())
```

</details>

##### 8.1. Magnitude distribution and large events

The histogram shows the distribution, with mean and median lines to help show its asymmetry. The largest-events table gives locations and dates within this file; it is not necessarily a complete list of the largest earthquakes in history.

<details>
<summary>Code for this step — cell 22</summary>

```python
plt.hist(df['magnitude'],bins=80,color='#0f766e',alpha=.8)
plt.axvline(df['magnitude'].mean(),color='#c2410c',ls='--',label='Mean')
plt.axvline(df['magnitude'].median(),color='#1d4ed8',ls=':',label='Median')
plt.title('Recorded earthquake magnitude distribution')
plt.xlabel('Magnitude (catalogue value; scale type unavailable)')
plt.ylabel('Event count')
plt.legend()
save_plot('04_magnitude_histogram')
display(top_events)
print('Mean:',df['magnitude'].mean(),'Median:',df['magnitude'].median(),'Maximum:',df['magnitude'].max())
```

</details>

![Magnitude histogram](../reports/figures/04_magnitude_histogram.png)

[Open the full-size image](../reports/figures/04_magnitude_histogram.png)

##### 8.2. Countries and places with the most records

Country counts are shown for all recorded earthquakes and for a common time period and magnitude threshold. More records alone do not mean greater risk or complete coverage.

<details>
<summary>Code for this step — cell 24</summary>

```python
fig,axes=plt.subplots(1,2,figsize=(15,6))
country_stats.head(12).sort_values('count').plot.barh(x='country',y='count',ax=axes[0],legend=False,color='#0f766e')
axes[0].set(title='Most recorded events: all magnitudes',xlabel='Event count',ylabel='Country / territory label')
country_comparison.head(12).sort_values('count').plot.barh(x='country',y='count',ax=axes[1],legend=False,color='#d97706')
axes[1].set(title='M >= 4.5, interior calendar years',xlabel='Event count',ylabel='Country / territory label')
save_plot('05_country_counts')
top_places=nearby.head(15).copy()
top_places['label']=top_places['nearby_place']+', '+top_places['region'].astype(str)
top_places.sort_values('count').plot.barh(x='label',y='count',legend=False,color='#0f766e',figsize=(12,7))
plt.title('Nearby named places: not events within city boundaries')
plt.xlabel('Associated event count')
plt.ylabel('Nearby place, region')
save_plot('06_nearby_places')
print('Country leader:',country_stats.iloc[0]['country'],int(country_stats.iloc[0]['count']))
display(nearby.head(10))
```

</details>

![Country counts](../reports/figures/05_country_counts.png)

[Open the full-size image](../reports/figures/05_country_counts.png)

![Nearby places](../reports/figures/06_nearby_places.png)

[Open the full-size image](../reports/figures/06_nearby_places.png)

##### 8.3. Yearly and monthly changes

Recorded counts, mean magnitude, and large events are examined separately. Counts can change because the recording network or data coverage changes. Monthly rates account for the number of days in each month; this alone does not establish seasonality in earthquake occurrence.

<details>
<summary>Code for this step — cell 26</summary>

```python
fig,axes=plt.subplots(2,1,figsize=(12,8),sharex=True)
axes[0].plot(yearly['year'],yearly['count'],marker='o',label='All recorded earthquakes')
controlled_years=comparison.groupby('year',observed=True).size()
axes[0].plot(controlled_years.index,controlled_years.values,marker='.',label='M >= 4.5, interior years')
axes[0].set(ylabel='Event count',title='Annual recorded counts and magnitude')
axes[0].legend()
axes[1].plot(yearly['year'],yearly['mean_magnitude'],label='Mean')
axes[1].plot(yearly['year'],yearly['median_magnitude'],label='Median')
axes[1].set(xlabel='Year (UTC)',ylabel='Magnitude');axes[1].legend()
save_plot('07_yearly_trends')
monthly.plot.bar(x='month',y='events_per_day',legend=False,color='#0f766e')
plt.title('Monthly event rate: M >= 4.5, interior years')
plt.xlabel('Calendar month (UTC)');plt.ylabel('Events per calendar day')
save_plot('08_monthly_rates')
year_month=comparison.groupby(['year','month'],observed=True).size().unstack(fill_value=0)
plt.figure(figsize=(12,9));sns.heatmap(year_month,cmap='YlOrRd')
plt.title('Recorded events by year and month (M >= 4.5)')
plt.xlabel('Month');plt.ylabel('Year')
save_plot('09_year_month_heatmap')
plt.fill_between(yearly['year'],yearly['count'].cumsum(),color='#0f766e',alpha=.3)
plt.plot(yearly['year'],yearly['count'].cumsum(),color='#0f766e')
plt.title('Cumulative recorded earthquakes');plt.xlabel('Year');plt.ylabel('Cumulative count')
save_plot('10_cumulative_events')
```

</details>

![Yearly trends](../reports/figures/07_yearly_trends.png)

[Open the full-size image](../reports/figures/07_yearly_trends.png)

![Monthly rates](../reports/figures/08_monthly_rates.png)

[Open the full-size image](../reports/figures/08_monthly_rates.png)

![Year month heatmap](../reports/figures/09_year_month_heatmap.png)

[Open the full-size image](../reports/figures/09_year_month_heatmap.png)

![Cumulative events](../reports/figures/10_cumulative_events.png)

[Open the full-size image](../reports/figures/10_cumulative_events.png)

##### 8.4. Depth and relationships between variables

The scatter plot uses a fixed sample to reduce overplotting. Correlations and summary tables use all available values within their stated scope. Missing depth excludes a row only from calculations that need depth.

<details>
<summary>Code for this step — cell 28</summary>

```python
fig,axes=plt.subplots(1,2,figsize=(14,5))
axes[0].hist(df['depth'].dropna(),bins=80,color='#0f766e')
axes[0].set(title='Depth distribution',xlabel='Depth (km)',ylabel='Count')
axes[1].scatter(plot_sample['depth'],plot_sample['magnitude'],s=6,alpha=.2,color='#0f766e')
axes[1].set(title='Depth vs magnitude: fixed sample',xlabel='Depth (km)',ylabel='Magnitude')
save_plot('11_depth_and_scatter')
plt.figure(figsize=(9,7));sns.heatmap(correlation,annot=True,fmt='.2f',cmap='coolwarm',vmin=-1,vmax=1)
plt.title('Pearson correlations; significance is a derived score')
save_plot('12_correlation_heatmap')
depth_plot=plot_sample.dropna(subset=['depth_group','magnitude'])
fig,axes=plt.subplots(1,2,figsize=(14,5))
sns.boxplot(data=depth_plot,x='depth_group',y='magnitude',ax=axes[0],color='#8dc9c2')
sns.violinplot(data=depth_plot,x='depth_group',y='magnitude',ax=axes[1],inner='quartile',cut=0,color='#8dc9c2')
for ax in axes:ax.set(xlabel='Depth group (km)',ylabel='Magnitude')
axes[0].set_title('Magnitude by depth: boxplot');axes[1].set_title('Magnitude by depth: violin plot')
save_plot('13_depth_group_comparison')
display(depth_stats)
```

</details>

![Depth and scatter](../reports/figures/11_depth_and_scatter.png)

[Open the full-size image](../reports/figures/11_depth_and_scatter.png)

![Correlation heatmap](../reports/figures/12_correlation_heatmap.png)

[Open the full-size image](../reports/figures/12_correlation_heatmap.png)

![Depth group comparison](../reports/figures/13_depth_group_comparison.png)

[Open the full-size image](../reports/figures/13_depth_group_comparison.png)

##### 8.5. Country magnitudes and the share of large events

The share has a defined denominator: events with magnitude at least 6 divided by events with magnitude at least 4.5 in the interior years. Only country groups with at least 100 comparison events enter the ranking, to avoid tiny groups dominating it.

<details>
<summary>Code for this step — cell 30</summary>

```python
selected_countries=['Japan','Chile','Indonesia']
country_plot=comparison[comparison['country'].isin(selected_countries)].sample(
    n=min(12000,len(comparison[comparison['country'].isin(selected_countries)])),random_state=SEED)
plt.figure(figsize=(10,5));sns.boxplot(data=country_plot,x='country',y='magnitude',order=selected_countries,color='#8dc9c2')
plt.title('Selected countries: M >= 4.5, interior years (sample)')
plt.xlabel('Country label');plt.ylabel('Magnitude')
save_plot('14_country_magnitude_boxplot')
strong_share=country_comparison[country_comparison['count']>=100].sort_values('strong_percent',ascending=False)
strong_share.head(12).sort_values('strong_percent').plot.barh(x='country',y='strong_percent',legend=False,color='#d97706',figsize=(11,6))
plt.title('Share of M >= 6 among M >= 4.5 events; n >= 100')
plt.xlabel('Share (%)');plt.ylabel('Country / territory label')
save_plot('15_strong_event_share')
save_table(strong_share,'strong_event_share')
mag_counts=df['magnitude_group'].value_counts(sort=False)
fig,axes=plt.subplots(1,2,figsize=(14,5))
axes[0].bar(mag_counts.index.astype(str),mag_counts.values,color='#0f766e')
axes[0].set(title='Magnitude bands',xlabel='Magnitude band',ylabel='Count')
wedges,_,_=axes[1].pie(mag_counts.values,autopct=lambda p: f'{p:.1f}%' if p>=2 else '',startangle=90)
axes[1].legend(wedges,mag_counts.index.astype(str),title='Magnitude band',loc='center left',bbox_to_anchor=(1,.5))
axes[1].set_title('Magnitude-band shares (small slices unlabeled)')
save_plot('16_magnitude_bands')
```

</details>

![Country magnitude boxplot](../reports/figures/14_country_magnitude_boxplot.png)

[Open the full-size image](../reports/figures/14_country_magnitude_boxplot.png)

![Strong event share](../reports/figures/15_strong_event_share.png)

[Open the full-size image](../reports/figures/15_strong_event_share.png)

![Magnitude bands](../reports/figures/16_magnitude_bands.png)

[Open the full-size image](../reports/figures/16_magnitude_bands.png)

##### 8.6. Basemap maps

The first map uses a fixed sample of all cleaned earthquakes. The second includes every event with magnitude at least 6. Color represents magnitude. These maps show recorded event locations, not predicted hazard.

<details>
<summary>Code for this step — cell 32</summary>

```python
from mpl_toolkits.basemap import Basemap
map_sample=df.sample(n=min(60000,len(df)),random_state=SEED)
for name,map_data,label in [('17_world_map',map_sample,'Fixed sample of recorded earthquakes'),
                            ('18_large_earthquake_map',df[df['magnitude']>=6],'All M >= 6 records in this dataset')]:
    fig,ax=plt.subplots(figsize=(15,7))
    world=Basemap(projection='cyl',llcrnrlon=-180,urcrnrlon=180,llcrnrlat=-80,urcrnrlat=85,resolution='c',ax=ax)
    world.drawmapboundary(fill_color='#e6f3f6')
    world.fillcontinents(color='#eeeeea',lake_color='#e6f3f6')
    world.drawcoastlines(linewidth=.35);world.drawcountries(linewidth=.25)
    points=world.scatter(map_data['longitude'].to_numpy(),map_data['latitude'].to_numpy(),latlon=True,
        c=map_data['magnitude'].to_numpy(),s=6 if '17_' in name else 13,cmap='plasma',alpha=.65,zorder=3)
    fig.colorbar(points,ax=ax,shrink=.65,label='Magnitude')
    ax.set(title=label,xlabel='Longitude (degrees)',ylabel='Latitude (degrees)')
    save_plot(name)

# خطوط ساحلی همین Basemap را ذخیره می‌کنم تا نقشه تعاملی اینترنت نخواهد.
coast_rows = []
for segment in world.coastsegs:
    for longitude, latitude in segment:
        coast_rows.append([longitude, latitude])
    coast_rows.append([np.nan, np.nan])
pd.DataFrame(coast_rows, columns=['longitude', 'latitude']).to_csv(
    ROOT/'data/maps/coastlines.csv', index=False)

```

</details>

![World map](../reports/figures/17_world_map.png)

[Open the full-size image](../reports/figures/17_world_map.png)

![Large earthquake map](../reports/figures/18_large_earthquake_map.png)

[Open the full-size image](../reports/figures/18_large_earthquake_map.png)

##### 8.7. Additional views

KDE, pair plots, two-dimensional density, and Q–Q plots show other aspects of the data. A more linear normal Q–Q plot suggests a closer fit to normality, but is not conclusive by itself. Candlesticks, confusion matrices, and ROC curves are not applicable because there is no OHLC series or classification model.

<details>
<summary>Code for this step — cell 34</summary>

```python
fig,axes=plt.subplots(1,2,figsize=(14,5))
sns.kdeplot(data=plot_sample,x='magnitude',fill=True,ax=axes[0],color='#0f766e')
axes[0].set_title('Magnitude KDE: fixed sample')
stats.probplot(plot_sample['magnitude'].sample(n=min(3000,len(plot_sample)),random_state=SEED),dist='norm',plot=axes[1])
axes[1].set_title('Magnitude normal Q-Q plot')
save_plot('19_kde_qq')
plt.hexbin(plot_sample['depth'],plot_sample['magnitude'],gridsize=45,mincnt=1,bins='log',cmap='viridis')
plt.colorbar(label='Bin count (log color scale)')
plt.title('Depth and magnitude: sample density');plt.xlabel('Depth (km)');plt.ylabel('Magnitude')
save_plot('20_depth_magnitude_hexbin')
pair_data=plot_sample[['magnitude','depth','significance']].dropna().head(1500)
sns.pairplot(pair_data,diag_kind='hist',plot_kws={'s':7,'alpha':.25})
plt.suptitle('Pairwise view: fixed sample, derived significance score',y=1.02)
save_plot('21_pairplot')
fig,axes=plt.subplots(1,2,figsize=(14,4))
for col in ['magnitude','depth']:
    x=np.sort(plot_sample[col].dropna())
    axes[0 if col=='magnitude' else 1].plot(x,np.arange(1,len(x)+1)/len(x))
    axes[0 if col=='magnitude' else 1].set(title=f'Empirical CDF: {col}',xlabel=col,ylabel='Cumulative fraction')
save_plot('22_ecdf')
fig,axes=plt.subplots(1,2,figsize=(13,4))
df['status'].value_counts().plot.bar(ax=axes[0],color='#0f766e')
df['tsunami'].value_counts(dropna=False).plot.bar(ax=axes[1],color='#d97706')
axes[0].set(title='Review status',ylabel='Count');axes[1].set(title='Tsunami information flag (not observed tsunamis)',ylabel='Count')
save_plot('23_status_flags')
```

</details>

![Kde qq](../reports/figures/19_kde_qq.png)

[Open the full-size image](../reports/figures/19_kde_qq.png)

![Depth magnitude hexbin](../reports/figures/20_depth_magnitude_hexbin.png)

[Open the full-size image](../reports/figures/20_depth_magnitude_hexbin.png)

![Pairplot](../reports/figures/21_pairplot.png)

[Open the full-size image](../reports/figures/21_pairplot.png)

![Ecdf](../reports/figures/22_ecdf.png)

[Open the full-size image](../reports/figures/22_ecdf.png)

![Status flags](../reports/figures/23_status_flags.png)

[Open the full-size image](../reports/figures/23_status_flags.png)

##### 8.8. Interactive Plotly charts

All three charts appear directly below this notebook cell. You can zoom, inspect point details, and rotate the 3D chart. `show` displays the chart in the notebook; `write_html` saves a separate browser copy. A fixed sample keeps the map manageable. The 3D view shows position and depth; inverted depth is not a geological model. The map uses local coastlines. Open the notebook in Jupyter and run its cells in order to interact with the charts. GitHub previews are not a live Jupyter session. The standalone HTML copies remain usable offline without Python. Static previews are embedded as well so the three charts remain visible when reading on GitHub. These previews represent the bundled dataset; the interactive plots use the current cell execution.

<details>
<summary>Code for this step — cell 36</summary>

```python
interactive_folder=ROOT/'reports/interactive'
fig=px.line(yearly,x='year',y=['count','strong_count'],title='Annual recorded earthquakes')
fig.write_html(interactive_folder/'yearly.html',include_plotlyjs=True)
if get_ipython() is not None:
    display(Markdown('**پیش‌نمایش ثابت برای مطالعه؛ نمودار تعاملی زیر آن است.**'))
    display(Image(filename=str(interactive_folder/'previews/yearly.png')))
    fig.show()
geo=map_sample.head(15000).copy()
fig=interactive_map(geo, 'Recorded earthquakes: fixed sample; longitude / latitude')
fig.write_html(interactive_folder/'world_map.html',include_plotlyjs=True)
if get_ipython() is not None:
    display(Markdown('**پیش‌نمایش ثابت برای مطالعه؛ نمودار تعاملی زیر آن است.**'))
    display(Image(filename=str(interactive_folder/'previews/world_map.png')))
    fig.show()
small=plot_sample.dropna(subset=['depth']).head(3000).copy()
small['below_reference_km']=-small['depth']
fig=px.scatter_3d(small,x='longitude',y='latitude',z='below_reference_km',color='magnitude',
    title='Location and negative depth: fixed sample',opacity=.5)
fig.write_html(interactive_folder/'depth_3d.html',include_plotlyjs=True)
if get_ipython() is not None:
    display(Markdown('**پیش‌نمایش ثابت برای مطالعه؛ نمودار تعاملی زیر آن است.**'))
    display(Image(filename=str(interactive_folder/'previews/depth_3d.png')))
    fig.show()
print('Browser copies saved in reports/interactive')
```

</details>

##### 8.9. Univariate views and trend comparison

Histograms cover the analytical numeric columns. Identifiers and Unix timestamps are not interpreted as physical measurements. The moving average smooths monthly recorded counts. Standardized trends help compare shapes without making their physical units equivalent.

<details>
<summary>Code for this step — cell 38</summary>

```python
fig,axes=plt.subplots(2,3,figsize=(15,8))
units={'magnitude':'Catalogue magnitude','depth':'Depth (km)','significance':'Score','latitude':'Latitude (degrees)','longitude':'Longitude (degrees)'}
for ax,col in zip(axes.flat,numeric_cols):
    ax.hist(df[col].dropna(),bins=65,color='#0f766e')
    ax.set(title=col,xlabel=units[col],ylabel='Count')
axes.flat[-1].axis('off')
save_plot('28_numeric_histograms')
fig,axes=plt.subplots(1,2,figsize=(14,5))
raw_types.head(10).sort_values('count').plot.barh(x='data_type',y='count',ax=axes[0],legend=False)
axes[0].set(title='Raw event types before earthquake filtering',xlabel='Count',ylabel='Event type')
df['region'].value_counts().head(12).sort_values().plot.barh(ax=axes[1],color='#0f766e')
axes[1].set(title='Most frequent region labels after cleaning',xlabel='Count',ylabel='Region label')
save_plot('29_categorical_counts')
monthly_series=comparison.set_index('date').resample('MS').size()
plt.plot(monthly_series.index,monthly_series.values,alpha=.4,label='Monthly count')
plt.plot(monthly_series.index,monthly_series.rolling(12,min_periods=12).mean(),label='12-month moving average')
plt.title('M >= 4.5: monthly counts and moving average')
plt.xlabel('UTC month');plt.ylabel('Event count');plt.legend()
save_plot('30_moving_average')
trend=yearly[yearly['year'].between(first_year+1,last_year-1)].copy()
standardized=StandardScaler().fit_transform(trend[['count','mean_magnitude']])
plt.plot(trend['year'],standardized[:,0],label='Annual count (z-score)')
plt.plot(trend['year'],standardized[:,1],label='Annual mean magnitude (z-score)')
plt.title('Relative annual patterns; standardized for shape only')
plt.xlabel('Year');plt.ylabel('Standardized value');plt.legend()
save_plot('31_scaled_yearly_comparison')
```

</details>

![Numeric histograms](../reports/figures/28_numeric_histograms.png)

[Open the full-size image](../reports/figures/28_numeric_histograms.png)

![Categorical counts](../reports/figures/29_categorical_counts.png)

[Open the full-size image](../reports/figures/29_categorical_counts.png)

![Moving average](../reports/figures/30_moving_average.png)

[Open the full-size image](../reports/figures/30_moving_average.png)

![Scaled yearly comparison](../reports/figures/31_scaled_yearly_comparison.png)

[Open the full-size image](../reports/figures/31_scaled_yearly_comparison.png)

#### 9. Statistical tests relevant to the data

Tests address specific questions with a significance level of 0.05. Failing to reject the null does not prove equality. A p-value alone does not show the size or practical importance of a difference.

Aftershocks and temporal structure may violate independence. Random sampling does not fully solve this. These are **exploratory catalog comparisons**, not definitive statements about earthquake mechanisms or every earthquake worldwide. Japan, Chile, and Indonesia are selected in advance rather than changed according to p-values.

Event comparisons use up to 1,000 records per country, restricted to magnitude at least 4.5 in the interior years. Actual samples and hypotheses are saved. The results contain 16 rows, including assumption checks and conditional comparisons; Bonferroni adjustment applies to the family of nine primary comparisons.

<details>
<summary>Code for this step — cell 40</summary>

```python
test_groups={}
sample_frames=[]
for country in selected_countries:
    group=comparison[comparison['country'].eq(country)]
    sample=group.sample(n=min(1000,len(group)),random_state=SEED)
    if len(sample)<30:
        raise ValueError(f'Not enough comparable records for {country}')
    test_groups[country]=sample['magnitude'].to_numpy()
    sample_frames.append(sample[['event_id','country','date','magnitude','depth']])
save_table(pd.concat(sample_frames),'statistical_sample')
a,b,c=[test_groups[x] for x in selected_countries]
test_rows=[]
def add_test(name, result, h0, n, detail, family='main'):
    test_rows.append({'test':name,'statistic':float(result[0]),'p_value':float(result[1]),
        'h0':h0,'sample_size':str(n),'detail':detail,'family':family})

for country,values in test_groups.items():
    add_test('Shapiro - '+country,stats.shapiro(values),'توزیع بزرگی در نمونه نرمال است',len(values),'نرمالیت نمونه؛ محدودیت دقت اندازه‌گیری وجود دارد','diagnostic')
levene=stats.levene(a,b,c,center='median')
add_test('Levene',levene,'واریانس سه گروه برابر است',[len(a),len(b),len(c)],'مقایسه پراکندگی؛ center=median','diagnostic')
add_test('Welch independent t',stats.ttest_ind(a,b,equal_var=False),'میانگین بزرگی ژاپن و شیلی برابر است',[len(a),len(b)],f'Mean Japan-Chile = {np.mean(a)-np.mean(b):.4f}; approximate inference; catalogue clustering remains')
add_test('Student independent t',stats.ttest_ind(a,b,equal_var=True),'میانگین بزرگی ژاپن و شیلی برابر است',[len(a),len(b)],'نسخه آموزشی با فرض واریانس برابر؛ نتیجه اصلی مستقل از Welch خوانده نمی‌شود','comparison_only')
add_test('One-way ANOVA',stats.f_oneway(a,b,c),'میانگین بزرگی سه کشور برابر است',[len(a),len(b),len(c)],'ANOVA کلاسیک؛ اگر واریانس یا نرمالیت مناسب نباشد نتیجه صرفاً مقایسه‌ای است','comparison_only')
add_test('Mann-Whitney U',stats.mannwhitneyu(a,b,alternative='two-sided'),'توزیع بزرگی دو گروه مستقل یکسان است',[len(a),len(b)],'تفاوت توزیع/رتبه؛ بدون فرض شکل یکسان، صرفاً آزمون میانه نیست')
add_test('Two-sample KS',stats.ks_2samp(a,b),'توزیع بزرگی دو گروه یکسان است',[len(a),len(b)],'بزرگی‌ها گرد شده‌اند؛ p آزمون پیوسته با وجود مقادیر مساوی تقریبی است')
annual_mean=comparison.groupby('year',observed=True)['magnitude'].mean()
add_test('One-sample t',stats.ttest_1samp(annual_mean,5),'میانگین میانگین‌های سالانه بزرگی برابر مرجع ۵ است',len(annual_mean),'مرجع ۵ انتخاب تحلیلی است؛ میانگین سال‌ها وزن برابر دارد؛ وابستگی زمانی ممکن است')
paired=comparison[comparison['country'].isin(['Japan','Chile'])].groupby(['year','country'],observed=True)['magnitude'].mean().unstack().dropna()
differences=paired['Japan']-paired['Chile']
save_table(paired.reset_index(),'paired_years')
add_test('Shapiro paired differences',stats.shapiro(differences),'اختلاف میانگین‌های سالانه نرمال است',len(differences),'بررسی اختلاف‌ها، نه هر ستون به‌تنهایی','diagnostic')
add_test('Paired t',stats.ttest_rel(paired['Japan'],paired['Chile']),'میانگین اختلاف ژاپن و شیلی در سال‌های مشترک صفر است',len(paired),f'Real matching key = year; mean difference = {differences.mean():.4f}; temporal dependence remains')
add_test('Wilcoxon paired',stats.wilcoxon(np.round(differences,10)),'توزیع اختلاف‌های زوجی حول صفر متقارن است',len(paired),'جفت‌سازی واقعی بر اساس سال؛ تفسیر جابه‌جایی نیازمند بررسی تقارن اختلاف‌هاست')
contingency=pd.crosstab(comparison.loc[comparison['country'].isin(selected_countries),'country'],comparison.loc[comparison['country'].isin(selected_countries),'strong'])
chi2,p,dof,expected=stats.chi2_contingency(contingency)
assert expected.min()>=5,'Expected frequencies too small for chi-square approximation'
add_test('Chi-square independence',(chi2,p),'کشور و دسته بزرگی حداقل ۶ مستقل‌اند',int(contingency.to_numpy().sum()),f'Min expected = {expected.min():.2f}; dof={dof}; catalogue counts only')
save_table(contingency.reset_index(),'contingency_country_strong')
expected_month=monthly['observed_calendar_days']/monthly['observed_calendar_days'].sum()*monthly['count'].sum()
add_test('Chi-square goodness of fit',stats.chisquare(monthly['count'],f_exp=expected_month),'نرخ ثبت روزانه رخداد در ماه‌ها یکسان است',int(monthly['count'].sum()),'تعداد روزهای ماه در انتظار لحاظ شده؛ خوشه‌بندی و تغییر پوشش، تفسیر فصلی را محدود می‌کنند')
pair_numeric=comparison[['magnitude','depth']].dropna().sample(n=min(3000,len(comparison[['magnitude','depth']].dropna())),random_state=SEED)
add_test('Pearson',stats.pearsonr(pair_numeric['magnitude'],pair_numeric['depth']),'همبستگی خطی عمق و بزرگی صفر است',len(pair_numeric),'نمونه واقعی؛ ارتباط علت را مشخص نمی‌کند')
tests=pd.DataFrame(test_rows)
main=tests['family'].eq('main')
tests['p_bonferroni']=np.nan
tests.loc[main,'p_bonferroni']=(tests.loc[main,'p_value']*main.sum()).clip(upper=1)
tests['decision']=np.where(tests['p_value']<.05,'رد H0 در مدل آزمون','شواهد کافی برای رد H0 نداریم')
tests['decision_adjusted']='این ردیف جزو خانواده مقایسه‌های اصلی نیست'
tests.loc[main,'decision_adjusted']=np.where(tests.loc[main,'p_bonferroni']<.05,'رد H0 پس از اصلاح ساده چندگانه','پس از اصلاح، شواهد کافی برای رد H0 نداریم')
tests['alpha']=.05
h1={'Welch independent t':'میانگین بزرگی ژاپن و شیلی متفاوت است',
    'Student independent t':'میانگین بزرگی ژاپن و شیلی متفاوت است',
    'One-way ANOVA':'حداقل یکی از میانگین‌های سه کشور متفاوت است',
    'Mann-Whitney U':'توزیع رتبه‌ای دو گروه تفاوت دارد',
    'Two-sample KS':'توزیع دو گروه متفاوت است',
    'One-sample t':'میانگین میانگین‌های سالانه با ۵ فرق دارد',
    'Paired t':'میانگین اختلاف زوج‌ها صفر نیست',
    'Wilcoxon paired':'توزیع اختلاف‌های زوجی حول صفر متقارن نیست',
    'Chi-square independence':'بین کشور و گروه بزرگی ارتباط وجود دارد',
    'Chi-square goodness of fit':'همه نرخ‌های ماهانه برابر نیستند',
    'Pearson':'همبستگی خطی صفر نیست','Levene':'حداقل یکی از واریانس‌ها متفاوت است'}
tests['h1']=tests['test'].map(h1).fillna('توزیع مورد بررسی نرمال نیست')
tests['assumption_note']='استقلال کامل رخدادها یا سال‌ها تضمین نشده؛ نتیجه اکتشافی است'
tests.loc[tests['test'].eq('One-way ANOVA'),'assumption_note']=f'Levene p={levene.pvalue:.4g}; نرمالیت و برابری واریانس در خروجی بررسی شوند؛ ANOVA مبنای نتیجه اصلی نیست'
tests['interpretation_scope']=np.where(main,'اکتشافی؛ با محدودیت استقلال و پوشش کاتالوگ','بررسی شرط یا مقایسه آموزشی؛ نتیجه اصلی نیست')
save_table(tests,'statistical_tests')
display(tests[['test','statistic','p_value','p_bonferroni','sample_size','decision_adjusted','interpretation_scope']].style.format({'statistic':'{:.4g}','p_value':'{:.4g}','p_bonferroni':'{:.4g}'}))
```

</details>

**Output from this step:**

| test | sample_size | statistic | p_value | p_bonferroni | decision_adjusted |
| --- | --- | --- | --- | --- | --- |
| Shapiro - Japan | 1000 | 0.757221 | 6.21702e-36 |  | Outside the primary comparison family |
| Shapiro - Chile | 1000 | 0.780383 | 1.35627e-34 |  | Outside the primary comparison family |
| Shapiro - Indonesia | 1000 | 0.812223 | 1.48108e-32 |  | Outside the primary comparison family |
| Levene | [1000, 1000, 1000] | 4.55898 | 0.0105454 |  | Outside the primary comparison family |
| Welch independent t | [1000, 1000] | -3.00267 | 0.00270989 | 0.024389 | Reject H0 after multiple-comparison adjustment |
| Student independent t | [1000, 1000] | -3.00267 | 0.00270938 |  | Outside the primary comparison family |
| One-way ANOVA | [1000, 1000, 1000] | 4.92507 | 0.00732113 |  | Outside the primary comparison family |
| Mann-Whitney U | [1000, 1000] | 465456 | 0.00682668 | 0.0614401 | Insufficient evidence to reject H0 after adjustment |
| Two-sample KS | [1000, 1000] | 0.067 | 0.0224387 | 0.201948 | Insufficient evidence to reject H0 after adjustment |
| One-sample t | 32 | -15.7474 | 2.43474e-16 | 2.19126e-15 | Reject H0 after multiple-comparison adjustment |
| Shapiro paired differences | 32 | 0.957325 | 0.231743 |  | Outside the primary comparison family |
| Paired t | 32 | -2.75981 | 0.00962197 | 0.0865978 | Insufficient evidence to reject H0 after adjustment |
| Wilcoxon paired | 32 | 137 | 0.0165329 | 0.148797 | Insufficient evidence to reject H0 after adjustment |
| Chi-square independence | 47099 | 15.6015 | 0.000409434 | 0.00368491 | Reject H0 after multiple-comparison adjustment |
| Chi-square goodness of fit | 190519 | 934.482 | 2.38853e-193 | 2.14967e-192 | Reject H0 after multiple-comparison adjustment |
| Pearson | 3000 | 0.0069336 | 0.704231 | 1 | Insufficient evidence to reject H0 after adjustment |

[Complete table](../reports/tables/statistical_tests.csv)

##### 9.1. Charts supporting the tests

Country distributions, paired differences, and the contingency table help show the data alongside p-values. The results table records hypotheses, sample sizes, and limitations.

<details>
<summary>Code for this step — cell 42</summary>

```python
fig,axes=plt.subplots(1,2,figsize=(14,5))
for country,values in test_groups.items():axes[0].hist(values,bins=25,density=True,alpha=.4,label=country)
axes[0].set(title='Actual independent-test samples',xlabel='Magnitude',ylabel='Density');axes[0].legend()
axes[1].boxplot([a,b,c],tick_labels=selected_countries)
axes[1].set(title='Test sample comparison',ylabel='Magnitude')
save_plot('24_test_samples')
fig,axes=plt.subplots(1,2,figsize=(14,5))
paired.plot(ax=axes[0],marker='o');axes[0].set(title='Matched by calendar year: M >= 4.5',ylabel='Annual mean magnitude',xlabel='Year')
axes[1].hist(differences,bins=12,color='#0f766e');axes[1].axvline(0,color='#c2410c',ls='--')
axes[1].set(title='Paired differences: Japan minus Chile',xlabel='Annual mean magnitude difference',ylabel='Year count')
save_plot('25_paired_tests')
fig,axes=plt.subplots(1,2,figsize=(13,5))
sns.heatmap(contingency,annot=True,fmt='d',cmap='Blues',ax=axes[0])
axes[0].set(title='Country x M >= 6 (observed counts)',xlabel='Strong indicator',ylabel='Country')
contingency.div(contingency.sum(axis=1),axis=0).plot.bar(stacked=True,ax=axes[1])
axes[1].set(title='Within-country proportions',ylabel='Fraction',xlabel='Country')
save_plot('26_chi_square')
stats.probplot(differences,dist='norm',plot=plt)
plt.title('Q-Q plot of paired annual differences')
save_plot('27_paired_qq')
```

</details>

![Test samples](../reports/figures/24_test_samples.png)

[Open the full-size image](../reports/figures/24_test_samples.png)

![Paired tests](../reports/figures/25_paired_tests.png)

[Open the full-size image](../reports/figures/25_paired_tests.png)

![Chi square](../reports/figures/26_chi_square.png)

[Open the full-size image](../reports/figures/26_chi_square.png)

![Paired qq](../reports/figures/27_paired_qq.png)

[Open the full-size image](../reports/figures/27_paired_qq.png)

##### 9.2. Methods that do not fit this problem

Methods are selected according to the data and the question:

- **Z test for a mean:** the population standard deviation is unknown, so a t test is used instead.
- **A/B experiment:** this observational catalog has no randomly assigned control and intervention groups. Country comparisons use Welch, Mann–Whitney, and chi-square methods; they are not labeled a real A/B experiment.
- **One-sample KS for normality:** there is no reference distribution with parameters specified in advance. Estimating the mean and standard deviation from this same sample and then using the standard KS p-value would be inappropriate. Shapiro and Q–Q plots are used here.

StandardScaler does not necessarily make a distribution normal. PCA, prediction models, and pipelines are not needed for this project's questions.

Method references: [KS](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kstest.html), [Wilcoxon](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html).

<details>
<summary>Code for this step — cell 44</summary>

```python
coverage=pd.DataFrame([
    ['t one sample','اجرا شد','میانگین سالانه در برابر مرجع مشخص'],
    ['Independent t / Welch','اجرا شد','Welch نتیجه اصلی؛ Student مقایسه مشروط'],
    ['Paired t','اجرا شد','سال مشترک، کلید جفت‌سازی واقعی'],
    ['Z mean','کاربرد ندارد','انحراف معیار جامعه معلوم نیست'],
    ['Chi-square independence and goodness of fit','اجرا شد','جدول کشور/بزرگی و نرخ ماهانه'],
    ['ANOVA','مقایسه مشروط','فرض واریانس برابر و نرمالیت باید لحاظ شود'],
    ['Mann-Whitney U','اجرا شد','دو نمونه مستقل'],
    ['Wilcoxon','اجرا شد','اختلاف‌های زوجی با فرض تقارن'],
    ['KS two sample','اجرا شد با محدودیت','گردشدگی مقادیر؛ p تقریبی'],
    ['KS one sample','کاربرد ندارد','توزیع مرجع ازقبل‌مشخص نیست'],
    ['A/B experiment','کاربرد ندارد','داده مشاهده‌ای و بدون مداخله تصادفی'],
    ['Shapiro / Levene / Q-Q','اجرا شد','بررسی فرض‌ها'],
    ['Multiple comparisons','اجرا شد','اصلاح ساده Bonferroni برای خانواده آزمون‌های اصلی'],
],columns=['method','status','reason'])
save_table(coverage,'test_coverage');display(coverage)
```

</details>

**Output from this step:**

| method | status | reason |
| --- | --- | --- |
| t one sample | Applied | Annual mean against a specified reference |
| Independent t / Welch | Applied | Welch is primary; Student is a conditional comparison |
| Paired t | Applied | Same year used as the pairing key |
| Z mean | Not applicable | Population standard deviation is unknown |
| Chi-square independence and goodness of fit | Applied | Country/magnitude contingency and monthly rates |
| ANOVA | Conditional comparison | Equal-variance and normality assumptions must be considered |
| Mann-Whitney U | Applied | Two independent samples |
| Wilcoxon | Applied | Paired differences, assuming symmetry |
| KS two sample | Applied with limitations | Rounded values; approximate p-value |
| KS one sample | Not applicable | Reference distribution not specified in advance |
| A/B experiment | Not applicable | Observational data without randomized intervention |
| Shapiro / Levene / Q-Q | Applied | Assumption checks |
| Multiple comparisons | Applied | Bonferroni adjustment for the primary test family |

[Complete table](../reports/tables/test_coverage.csv)

#### 10. Answers from the actual outputs

Each question gets a short answer and a path to the supporting evidence. More records are not equated with more actual earthquakes or higher risk. The notebook builds its answers from the current run's variables rather than inserting fixed numbers.

<details>
<summary>Code for this step — cell 46</summary>

```python
leader=country_stats.iloc[0]
place_leader=nearby.iloc[0]
max_event=top_events.iloc[0]
year_leader=yearly.loc[yearly['count'].idxmax()]
month_leader=monthly.loc[monthly['events_per_day'].idxmax()]
share_leader=strong_share.iloc[0]
depth_leader=depth_stats.loc[depth_stats['count'].idxmax()]
country_means=comparison[comparison['country'].isin(selected_countries)].groupby('country',observed=True)['magnitude'].mean()
r_full=df[['magnitude','depth']].corr().iloc[0,1]
questions=[
 ['Q01','چند رخداد و چه بازه‌ای داریم؟',f"فایل خام {len(df_raw):,} سطر داشت. بعد از مراحل ثبت‌شده {len(df):,} زلزله باقی موند؛ از {df['date'].min()} تا {df['date'].max()}. سال‌های مرزی در مقایسه اصلی حذف شدند.",'yearly.csv','07_yearly_trends.png'],
 ['Q02','بزرگی زلزله‌ها چقدر بوده؟',f"میانگین بزرگی {df['magnitude'].mean():.3f} و میانه {df['magnitude'].median():.3f} بود. این بزرگی ثبت‌شده است، نه شدت خسارت.",'descriptive_statistics.csv','04_magnitude_histogram.png'],
 ['Q03','بزرگ‌ترین رخداد کجا و چه زمانی بود؟',f"بالاترین بزرگی فایل {max_event['magnitude']:.2f} است؛ {max_event['place']} در {max_event['date']}. رخدادهای هم‌اندازه هم در جدول بررسی می‌شن.",'largest_events.csv','18_large_earthquake_map.png'],
 ['Q04','کدوم کشور بیشترین ثبت رو داشت؟',f"بین برچسب‌های شناسایی‌شده، {leader['country']} با {int(leader['count']):,} رخداد اول بود. {df['country'].eq('Unknown / offshore').mean()*100:.2f}% رخدادها کشور مشخص ندارند. جدول آستانه مشترک ۴٫۵ هم جدا آماده شده.",'countries.csv','05_country_counts.png'],
 ['Q05','کدوم مکان نام‌برده‌شده بیشترین رخداد رو داشت؟',f"{place_leader['nearby_place']} در {place_leader['region']} با {int(place_leader['count']):,} رخداد مرتبط اول بود. این عدد رخداد در مرز شهر نیست.",'nearby_places.csv','06_nearby_places.png'],
 ['Q06','تعداد ثبت‌ها در سال‌ها چطور تغییر کرده؟',f"بیشترین تعداد در جدول همه بزرگی‌ها مربوط به {int(year_leader['year'])} با {int(year_leader['count']):,} رخداد است. تغییر تعداد، بدون بررسی پوشش ثبت، رشد واقعی زلزله را ثابت نمی‌کنه.",'yearly.csv','07_yearly_trends.png'],
 ['Q07','کدوم ماه نرخ ثبت بالاتری داشت؟',f"در بازه مقایسه‌ای، ماه {int(month_leader['month'])} با {month_leader['events_per_day']:.3f} رخداد در روز بالاتر بود. این نتیجه اثبات رابطه فصل و زلزله نیست.",'monthly.csv','08_monthly_rates.png'],
 ['Q08','بزرگی زلزله‌های کشورها چه فرقی داشت؟','میانگین در داده مقایسه‌ای: '+ '; '.join(f'{k}: {v:.3f}' for k,v in country_means.items())+'. فرض‌ها و p آزمون‌ها در جدول آماری آمده؛ تعبیر آن‌ها اکتشافی است.','country_comparison.csv','14_country_magnitude_boxplot.png'],
 ['Q09','بیشتر زلزله‌ها در چه عمقی بودن؟',f"گروه {depth_leader['depth_group']} با {int(depth_leader['count']):,} رخداد بیشترین تعداد را داشت. میانه عمق {df['depth'].median():.3f} کیلومتر است.",'depth_groups.csv','11_depth_and_scatter.png'],
 ['Q10','عمق و بزرگی با هم رابطه دارن؟',f"ضریب پیرسون در کل زوج‌های دارای داده {r_full:.4f} است. در نمونه آزمون با آستانه ۴٫۵ و سال‌های میانی، ضریب {tests.loc[tests['test'].eq('Pearson'),'statistic'].iloc[0]:.4f} بود؛ دامنه دو محاسبه فرق دارد و رابطه به انتخاب داده حساس است. همبستگی علت را مشخص نمی‌کنه.",'correlation.csv','12_correlation_heatmap.png'],
 ['Q11','بزرگی در گروه‌های عمق چه فرقی داره؟','میانگین هر گروه: '+ '; '.join(f"{row.depth_group}: {row.mean_magnitude:.3f}" for row in depth_stats.itertuples())+'. مقایسه توصیفی است؛ اندازه گروه‌ها برابر نیست.','depth_groups.csv','13_depth_group_comparison.png'],
 ['Q12','کدوم کشور سهم بالاتری از رخدادهای بزرگ داشت؟',f"در گروه‌های حداقل ۱۰۰ رخدادی و آستانه مشترک، {share_leader['country']} با سهم {share_leader['strong_percent']:.2f}% برای بزرگی حداقل ۶ اول بود. مخرج، رخدادهای حداقل ۴٫۵ همان بازه است.",'strong_event_share.csv','15_strong_event_share.png']
]
answers=pd.DataFrame(questions,columns=['id','question','answer','table','figure'])
save_table(answers,'question_answers')
for row in answers.itertuples():
    if get_ipython() is not None:
        display(Markdown(f'### {row.id} — {row.question}\n\n{row.answer}'))
        display(Image(filename=str(ROOT/'reports/figures'/row.figure)))
    else:
        print(row.id,row.question,'\n',row.answer,'\n')
```

</details>

#### 11. Final column information and saved outputs

The final information table records data types, missing values, and treatments. Dates, identifiers, and categories are not treated as continuous measurements in every chart. Non-numeric columns have frequency tables and count charts.

The processed data is saved for the app. Raw data, outputs, and code are kept separately. Tables, tests, answers, and charts are stored under `reports`. The HTML report is rebuilt from the new tables at the end of the run.

<details>
<summary>Code for this step — cell 48</summary>

```python
final_info=pd.DataFrame({'dtype':df.dtypes.astype(str),'missing_after':df.isna().sum(),'unique':df.nunique()}).rename_axis('variable').reset_index()
before_lookup=quality_before.set_index('column')['missing'].to_dict()
final_info['original_column']=final_info['variable'].replace({'magnitude':'magnitudo','region':'state'})
final_info['missing_before']=final_info['original_column'].map(before_lookup)
final_info=final_info.merge(summary[['variable','mean','median','std','min','max','iqr','skewness']],on='variable',how='left')
final_info['treatment']=np.where(final_info['original_column'].isin(df_raw.columns),'نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log','ستون مشتق‌شده؛ تعریف در نوت‌بوک')
save_table(final_info,'final_information')
display(final_info)
df.to_parquet(ROOT/'data/processed/earthquakes.parquet',index=False,compression='zstd')
overview={'raw_rows':len(df_raw),'raw_columns':df_raw.shape[1],'clean_rows':len(df),'clean_columns':df.shape[1],'date_min':str(df['date'].min()),'date_max':str(df['date'].max()),
 'mean_magnitude':float(df['magnitude'].mean()),'median_magnitude':float(df['magnitude'].median()),
 'max_magnitude':float(df['magnitude'].max()),'unresolved_country_percent':float(df['country'].eq('Unknown / offshore').mean()*100),
 'comparison_years':[first_year+1,last_year-1],'comparison_min_magnitude':4.5,'comparison_rows':len(comparison),
 'plots_sample_seed':SEED,'date_time_conflicts':int(time_conflicts),'sql_rows':sql_event_count,'sql_events_min_magnitude':4.5}
write_json(overview,ROOT/'reports/overview.json')
create_report(answers, overview)
print('Final rows and columns:', df.shape)
print('Analysis finished. Raw data was not modified.')
```

</details>

**Output from this step:**

| variable | dtype | missing_after | treatment |
| --- | --- | --- | --- |
| time | int64 | 0 | Type and validity checked; decisions in cleaning_log |
| place | string | 0 | Type and validity checked; decisions in cleaning_log |
| status | category | 0 | Type and validity checked; decisions in cleaning_log |
| tsunami | int64 | 0 | Type and validity checked; decisions in cleaning_log |
| significance | int64 | 0 | Type and validity checked; decisions in cleaning_log |
| data_type | category | 0 | Type and validity checked; decisions in cleaning_log |
| magnitude | float64 | 0 | Type and validity checked; decisions in cleaning_log |
| region | str | 0 | Type and validity checked; decisions in cleaning_log |
| longitude | float64 | 0 | Type and validity checked; decisions in cleaning_log |
| latitude | float64 | 0 | Type and validity checked; decisions in cleaning_log |
| depth | float64 | 0 | Type and validity checked; decisions in cleaning_log |
| date | datetime64[us, UTC] | 0 | Type and validity checked; decisions in cleaning_log |
| event_id | int64 | 0 | Derived column; defined in the notebook |
| year | int16 | 0 | Derived column; defined in the notebook |
| month | int8 | 0 | Derived column; defined in the notebook |
| hour | int8 | 0 | Derived column; defined in the notebook |
| strong | int8 | 0 | Derived column; defined in the notebook |
| depth_group | category | 0 | Derived column; defined in the notebook |
| magnitude_group | category | 0 | Derived column; defined in the notebook |
| country | category | 0 | Derived column; defined in the notebook |
| mapping_method | category | 0 | Derived column; defined in the notebook |
| nearby_place | object | 0 | Derived column; defined in the notebook |
| city_candidate | boolean | 0 | Derived column; defined in the notebook |
| location_id | int64 | 0 | Derived column; defined in the notebook |

[Complete table](../reports/tables/final_information.csv)

#### 12. Conclusions and limitations

Each question has a numerical answer and supporting chart. The analysis covers the difference between mean and median magnitude, the share of large events, depths, and spatial patterns in this file.

- This is a recorded-event catalog, with uneven recording coverage across countries and periods.
- Magnitude scale type is not a separate field, so all values are not labeled Richter or Mw.
- Countries are extracted from location text. Ambiguous and offshore regions remain visible in the results.
- Potentially valid outliers remain, and essential missing values are not filled with artificial averages.
- Aftershocks and temporal structure limit independence. P-values are exploratory, with multiple-comparison adjustment for the primary family.
- The project does not build an earthquake prediction model, make causal claims, or invent an A/B experiment.

Future work could use original catalog identifiers and geographic boundaries to improve location assignment and duplicate review. That is outside the current analysis.

Run the app with `streamlit run app.py` and the API with `uvicorn api:app --host 127.0.0.1 --port 8000`. Installation, Colab, and database instructions are above.

<a id="interactive-previews"></a>
### Interactive charts and previews

All three charts are interactive inside [section 8.8 of the main notebook](../notebooks/earthquake_analysis.ipynb). Open it in Jupyter and run the cells in order to zoom, inspect points, and rotate the 3D view. GitHub displays static previews here. Use the notebook and the previews below to view the results; opening an HTML file is not required.

#### Interactive yearly trend

![Interactive yearly trend](../reports/interactive/previews/yearly.png)


#### Interactive world map

![Interactive world map](../reports/interactive/previews/world_map.png)


#### Location and depth in three dimensions

![Location and depth in three dimensions](../reports/interactive/previews/depth_3d.png)


<a id="output-tables"></a>
### Output tables

The tables are saved with UTF-8 encoding and can be inspected independently of the charts. Original CSV text fields may be in Persian; the selected tables shown in this README are translated for reading, with their values unchanged.

- [cleaning_log](../reports/tables/cleaning_log.csv)
- [contingency_country_strong](../reports/tables/contingency_country_strong.csv)
- [correlation](../reports/tables/correlation.csv)
- [countries](../reports/tables/countries.csv)
- [country_comparison](../reports/tables/country_comparison.csv)
- [country_mapping](../reports/tables/country_mapping.csv)
- [covariance](../reports/tables/covariance.csv)
- [data_dictionary](../reports/tables/data_dictionary.csv)
- [depth_groups](../reports/tables/depth_groups.csv)
- [descriptive_statistics](../reports/tables/descriptive_statistics.csv)
- [event_types_before_filter](../reports/tables/event_types_before_filter.csv)
- [final_information](../reports/tables/final_information.csv)
- [largest_events](../reports/tables/largest_events.csv)
- [magnitude_sensitivity](../reports/tables/magnitude_sensitivity.csv)
- [monthly](../reports/tables/monthly.csv)
- [nearby_places](../reports/tables/nearby_places.csv)
- [outlier_review](../reports/tables/outlier_review.csv)
- [paired_years](../reports/tables/paired_years.csv)
- [quality_before](../reports/tables/quality_before.csv)
- [question_answers](../reports/tables/question_answers.csv)
- [scaling_example](../reports/tables/scaling_example.csv)
- [sql_country_summary](../reports/tables/sql_country_summary.csv)
- [statistical_sample](../reports/tables/statistical_sample.csv)
- [statistical_tests](../reports/tables/statistical_tests.csv)
- [strong_event_share](../reports/tables/strong_event_share.csv)
- [test_coverage](../reports/tables/test_coverage.csv)
- [unresolved_extreme_magnitudes](../reports/tables/unresolved_extreme_magnitudes.csv)
- [unresolved_regions](../reports/tables/unresolved_regions.csv)
- [yearly](../reports/tables/yearly.csv)


## 13. Every table inside the notebook
All 30 project tables are displayed here, including quality, cleaning, descriptive statistics, tests, and complete answers. Tables with at most 1,000 rows are displayed in full with every column and untruncated text.

The three larger tables (nearby places, the scaling sample, and the statistical sample) initially show 20 rows with the total count stated. Every row remains in `all_tables`; the next cell lets you inspect any range inside Jupyter. Previewing rows does not discard observations.

<details>
<summary>Code — cell 51</summary>

```python
table_titles = {
    'checklist_coverage': 'پوشش چک‌لیست',
    'cleaning_log': 'مراحل پاک‌سازی',
    'contingency_country_strong': 'جدول توافقی کشور و رخداد بزرگ',
    'correlation': 'ضریب همبستگی',
    'countries': 'آمار کشورها در کل داده',
    'country_comparison': 'آمار کشورها در بازه مقایسه',
    'country_mapping': 'نگاشت برچسب‌های مکانی به کشور',
    'covariance': 'کوواریانس',
    'data_dictionary': 'معنی و نوع ستون‌ها',
    'depth_groups': 'آمار گروه‌های عمق',
    'descriptive_statistics': 'آمار توصیفی',
    'event_types_before_filter': 'نوع رخدادها پیش از فیلتر زلزله',
    'final_information': 'اطلاعات نهایی ستون‌ها',
    'largest_events': 'بزرگ‌ترین رخدادها',
    'magnitude_sensitivity': 'بررسی حساسیت بزرگی',
    'monthly': 'نرخ ثبت ماهانه',
    'nearby_places': 'مکان‌های نام‌برده‌شده نزدیک رخداد',
    'outlier_review': 'بررسی داده‌های پرت',
    'paired_years': 'سال‌های مشترک آزمون زوجی',
    'quality_before': 'کیفیت اولیه داده',
    'question_answers': 'هر ۱۲ سؤال و پاسخ کامل',
    'scaling_example': 'نمونه مقیاس‌بندی',
    'sql_country_summary': 'خلاصه کشورها از جدول جزئیات SQL',
    'statistical_sample': 'نمونه‌های آزمون‌های آماری',
    'statistical_tests': 'نتیجه کامل آزمون‌ها و فرضیه‌ها',
    'strong_event_share': 'سهم رخدادهای بزرگ',
    'test_coverage': 'پوشش آزمون‌های استاد',
    'unresolved_extreme_magnitudes': 'بزرگی‌های بسیار منفی نیازمند بررسی',
    'unresolved_regions': 'منطقه‌های با کشور نامشخص',
    'yearly': 'آمار سالانه',
}
all_tables = {}
for path in sorted((ROOT/'reports/tables').glob('*.csv')):
    all_tables[path.stem] = pd.read_csv(path)

table_catalog = pd.DataFrame([
    {'table_name': name, 'title': table_titles.get(name, name),
     'rows': len(table), 'columns': len(table.columns)}
    for name, table in all_tables.items()
])
display(table_catalog)

for name, table in all_tables.items():
    display(Markdown(f"### {table_titles.get(name, name)} (`{name}`)"))
    if len(table) <= 1000:
        visible = table
        print(f'نمایش کامل: {len(table):,} ردیف')
    else:
        visible = table.head(20)
        print(f'نمایش ۲۰ ردیف اول از {len(table):,} ردیف؛ بقیه در بخش صفحه‌بندی قابل دیدن هستند.')
    with pd.option_context('display.max_rows', None, 'display.max_columns', None,
                          'display.max_colwidth', None):
        display(visible)
```

</details>


## 14. Browse more rows inside Jupyter
Choose a name from the catalogue's `table_name` column. Set `start_row` (zero-based) and `rows_per_page`, then run this cell. For the next 20-row page, change the start from 0 to 20.

All columns and full text are shown for the selected rows. Pagination changes only the display, not the data or analysis. It works in a running Jupyter session; GitHub shows the saved output.

<details>
<summary>Code — cell 53</summary>

```python
table_name = 'nearby_places'
start_row = 0
rows_per_page = 20

assert table_name in all_tables, 'نام جدول را از فهرست بالا انتخاب کن.'
assert start_row >= 0 and rows_per_page > 0, 'شروع باید صفر یا مثبت و تعداد ردیف باید مثبت باشد.'
selected_table = all_tables[table_name]
page = selected_table.iloc[start_row:start_row + rows_per_page]
print(f'{table_name}: {len(selected_table):,} ردیف در کل؛ نمایش {len(page)} ردیف از شماره {start_row}')
with pd.option_context('display.max_rows', None, 'display.max_columns', None,
                      'display.max_colwidth', None):
    display(page)
```

</details>
