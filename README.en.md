# Analysis of recorded earthquakes, 1990–2023

[فارسی](README.md) | **English**

Author: **shervin-farokhipour** · Data analysis course project

[Answers](#answers) · [All charts](#charts) · [Full report and code](docs/analysis.en.md) · [Complete package](https://github.com/shervin-farokhipour/earthquake_analysis/releases/latest)

This project examines earthquake magnitudes, countries and places with more recorded events, and changes in recording over time. The workflow covers data understanding, cleaning, descriptive statistics, grouping, maps, and relevant statistical tests using pandas, NumPy, SciPy, and statistical charts.

## Main results

| Item | Result |
|---|---:|
| Raw data | 3,445,751 rows and 12 columns |
| Cleaned data | 3,344,750 rows and 24 columns, including derived features |
| Actual period | January 1, 1990 to July 29, 2023, UTC |
| Mean / median magnitude | 1.78 / 1.46 |
| Maximum magnitude | 9.1 |
| Most records among identified country labels | United States; 2,699,187 events |

Recording coverage affects counts, so this is not a country hazard ranking. Magnitude is different from damage intensity, and a nearby named place does not establish city boundaries.

## Where to start

| File | Purpose |
|---|---|
| [Main notebook](notebooks/earthquake_analysis.ipynb) | Complete code, cleaning, analysis, and saved outputs |
| [Statistical tests](notebooks/statistical_tests.ipynb) | Step-by-step statistical analysis |
| [Database and SQL](notebooks/database_queries.ipynb) | SELECT, JOIN, and GROUP BY in Jupyter |
| [Colab setup](notebooks/colab_start.ipynb) | Setup using the complete package |
| [Full English report](docs/analysis.en.md) | Every stage, all 24 code sections, charts, and selected tables |
| [HTML report](reports/report.html) | Open the downloaded file in a browser; Python is not needed to read it |
| [Question-and-answer table](reports/tables/question_answers.csv) | All 12 questions, numerical answers, and evidence paths |

Documentation is bilingual. Original notebook comments, generated text, and some CSV text fields remain in Persian. The full English report translates the explanations and selected tables; its code stays identical to the notebook.

## Two ways to download

- **Complete package:** download **`earthquake_analysis_complete.zip`** from the [latest Release](https://github.com/shervin-farokhipour/earthquake_analysis/releases/latest). It contains raw data, cleaned data, SQLite, and all outputs. A SHA-256 checksum file is provided alongside it.
- **Repository source:** **Code → Download ZIP** or `git clone` provides code, notebooks, and lightweight outputs. Raw data, Parquet, and SQLite are excluded. Run `download_data.py` before `run_analysis.py`.

GitHub's automatically generated “Source code” release archives also contain only repository files. Select the specifically named `earthquake_analysis_complete.zip` asset for the package with data. If the repository is private, downloads require an account with access.

## Install and run

Python 3.11 is recommended. Extract the entire archive and open a terminal in the folder containing `requirements.txt`. On Windows, activation is optional; use the environment's Python directly:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe download_data.py
.venv\Scripts\python.exe run_analysis.py
```

The download script skips downloading when the raw file is already present. Initial download needs internet; analysis runs locally once the data is available. A full run rebuilds outputs and leaves the raw file unchanged.

On macOS or Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python download_data.py
.venv/bin/python run_analysis.py
```

For cell-by-cell work, open the main notebook in Jupyter or VS Code, choose this environment's kernel, and select **Restart Kernel and Run All**. To install and launch Jupyter on Windows:

```powershell
.venv\Scripts\python.exe -m pip install notebook
.venv\Scripts\python.exe -m notebook
```

The SQL and statistical notebooks need the processed data: use the full package or run the main analysis first. Several million rows require adequate memory and disk space. [Colab instructions](notebooks/colab_start.ipynb) are included; an actual cloud run has not been verified.

## App and API

Once the data and database are ready, start either service in a separate terminal:

```powershell
.venv\Scripts\python.exe -m streamlit run app.py
.venv\Scripts\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8000
```

Streamlit has five pages: summary, events, statistical tests, quality, and charts. After starting the API, its documentation is at [localhost:8000/docs](http://127.0.0.1:8000/docs). The `/health`, `/summary`, `/countries`, `/years`, and `/events` endpoints are read-only.

SQLite summary tables cover all cleaned earthquakes. The `events` detail table and app/API event filters cover **198,484 events with magnitude at least 4.5**. Every cleaned row remains in Parquet. [Database and method details](docs/analysis.en.md)

<a id="answers"></a>
## Project questions and answers

| Question | Answer and evidence |
|---|---|
| Q01 — How many events and what period does the dataset cover? | The raw file had 3,445,751 rows. After the documented cleaning steps, 3,344,750 earthquakes remained, from 1990-01-01 00:22:33.990000+00:00 to 2023-07-29 11:08:57.884000+00:00. The boundary years are excluded from the main comparison period. [Evidence table](reports/tables/yearly.csv) · [Chart](reports/figures/07_yearly_trends.png) |
| Q02 — What were the earthquake magnitudes? | Mean magnitude was 1.780 and median magnitude was 1.460. These are recorded magnitudes, not measures of damage intensity. [Evidence table](reports/tables/descriptive_statistics.csv) · [Chart](reports/figures/04_magnitude_histogram.png) |
| Q03 — Where and when was the largest recorded event? | The highest magnitude in this file is 9.10: the 2004 Sumatra – Andaman Islands Earthquake at 2004-12-26 00:58:53.450000+00:00. The largest-events table also allows inspection of ties. [Evidence table](reports/tables/largest_events.csv) · [Chart](reports/figures/18_large_earthquake_map.png) |
| Q04 — Which country had the most records? | Among identified labels, the United States ranked first with 2,699,187 events. Country is unknown for 2.28% of events. A separate table uses the common magnitude threshold of 4.5. [Evidence table](reports/tables/countries.csv) · [Chart](reports/figures/05_country_counts.png) |
| Q05 — Which named nearby place had the most associated events? | Cobb, California ranked first with 231,215 associated events. This is not a count of events within city boundaries. [Evidence table](reports/tables/nearby_places.csv) · [Chart](reports/figures/06_nearby_places.png) |
| Q06 — How did recorded counts change across years? | In the all-magnitude yearly table, 2020 had the most records: 171,490. Without checking recording coverage, a change in counts does not establish a real increase in earthquake occurrence. [Evidence table](reports/tables/yearly.csv) · [Chart](reports/figures/07_yearly_trends.png) |
| Q07 — Which month had the highest recorded daily rate? | In the comparison period, March ranked highest with 17.885 events per day. This does not establish a seasonal cause of earthquakes. [Evidence table](reports/tables/monthly.csv) · [Chart](reports/figures/08_monthly_rates.png) |
| Q08 — How did magnitudes differ between countries? | Mean magnitudes in the comparison data were Chile: 4.863, Indonesia: 4.847, and Japan: 4.820. Assumptions and p-values are recorded in the statistical results; interpretation is exploratory. [Evidence table](reports/tables/country_comparison.csv) · [Chart](reports/figures/14_country_magnitude_boxplot.png) |
| Q09 — At what depths did most earthquakes occur? | The shallow group, depth at most 70 km, had the most events: 3,058,777. Median depth was 7.997 km. [Evidence table](reports/tables/depth_groups.csv) · [Chart](reports/figures/11_depth_and_scatter.png) |
| Q10 — Are depth and magnitude related? | Pearson correlation across all available pairs was 0.3596. In the statistical sample restricted to magnitude at least 4.5 and the interior years, it was 0.0069. These calculations cover different populations, showing sensitivity to data selection. Correlation does not establish causation. [Evidence table](reports/tables/correlation.csv) · [Chart](reports/figures/12_correlation_heatmap.png) |
| Q11 — How did magnitude differ across depth groups? | Mean magnitudes were 1.678 for shallow events (at most 70 km), 2.712 for intermediate events (over 70 to 300 km), and 4.343 for deep events (over 300 km). This is a descriptive comparison with unequal group sizes. [Evidence table](reports/tables/depth_groups.csv) · [Chart](reports/figures/13_depth_group_comparison.png) |
| Q12 — Which country had the highest share of large events? | Among groups with at least 100 comparison events, Panama ranked first with 7.71% having magnitude at least 6. The denominator is all events with magnitude at least 4.5 in the same comparison period. [Evidence table](reports/tables/strong_event_share.csv) · [Chart](reports/figures/15_strong_event_share.png) |

## Methods and limitations

Cleaning removed 16,869 exact duplicates, 83,522 non-earthquake events, and 610 magnitudes exactly equal to `-9.99`. Other negative magnitudes and depths were not automatically deleted. IQR flags unusual values; 30 remaining extreme negative magnitudes are documented separately with a sensitivity comparison.

Descriptive analysis includes means, medians, quartiles, variance, standard deviation, IQR, skewness, covariance, and correlation. The main comparison uses 1991–2022 and magnitude at least 4.5; overall counts have their own stated scope.

The report includes one-sample t, Welch, Student, paired t, ANOVA, Mann–Whitney, Wilcoxon, two-sample KS, chi-square, Pearson, Shapiro, and Levene. Pairing uses common years, and the nine primary comparisons receive Bonferroni adjustment. Hypotheses and results are in the [test table](reports/tables/statistical_tests.csv) and [statistical notebook](notebooks/statistical_tests.ipynb).

- Recording coverage differs across countries and years; a common threshold does not guarantee completeness.
- Countries come from location text; about 2.28% remain unknown. City boundaries are not checked.
- Magnitude scale type is unspecified; values are not all labeled Richter or Mw. The tsunami flag does not confirm a tsunami.
- Aftershocks and temporal structure can violate independence. Statistical results are exploratory; classical Student and ANOVA are conditional comparisons.
- The project does not predict earthquakes or establish causation.

<a id="charts"></a>
## All charts

Expand the gallery below. Explanations and code for each chart are in the [full report](docs/analysis.en.md#steps).

<details>
<summary>Show all 31 analytical charts</summary>

![Missing before](reports/figures/01_missing_before.png)

![Boxplots outliers](reports/figures/02_boxplots_outliers.png)

![Depth transform](reports/figures/03_depth_transform.png)

![Magnitude histogram](reports/figures/04_magnitude_histogram.png)

![Country counts](reports/figures/05_country_counts.png)

![Nearby places](reports/figures/06_nearby_places.png)

![Yearly trends](reports/figures/07_yearly_trends.png)

![Monthly rates](reports/figures/08_monthly_rates.png)

![Year month heatmap](reports/figures/09_year_month_heatmap.png)

![Cumulative events](reports/figures/10_cumulative_events.png)

![Depth and scatter](reports/figures/11_depth_and_scatter.png)

![Correlation heatmap](reports/figures/12_correlation_heatmap.png)

![Depth group comparison](reports/figures/13_depth_group_comparison.png)

![Country magnitude boxplot](reports/figures/14_country_magnitude_boxplot.png)

![Strong event share](reports/figures/15_strong_event_share.png)

![Magnitude bands](reports/figures/16_magnitude_bands.png)

![World map](reports/figures/17_world_map.png)

![Large earthquake map](reports/figures/18_large_earthquake_map.png)

![Kde qq](reports/figures/19_kde_qq.png)

![Depth magnitude hexbin](reports/figures/20_depth_magnitude_hexbin.png)

![Pairplot](reports/figures/21_pairplot.png)

![Ecdf](reports/figures/22_ecdf.png)

![Status flags](reports/figures/23_status_flags.png)

![Numeric histograms](reports/figures/28_numeric_histograms.png)

![Categorical counts](reports/figures/29_categorical_counts.png)

![Moving average](reports/figures/30_moving_average.png)

![Scaled yearly comparison](reports/figures/31_scaled_yearly_comparison.png)

![Test samples](reports/figures/24_test_samples.png)

![Paired tests](reports/figures/25_paired_tests.png)

![Chi square](reports/figures/26_chi_square.png)

![Paired qq](reports/figures/27_paired_qq.png)

</details>

## Interactive charts

GitHub does not execute interactive HTML inside a README. Static previews appear below; open the HTML files from the downloaded package in a browser. All three support offline interaction.

### Yearly trend

![Yearly trend](reports/interactive/previews/yearly.png)

[Interactive HTML file](reports/interactive/yearly.html)

### World map

![World map](reports/interactive/previews/world_map.png)

[Interactive HTML file](reports/interactive/world_map.html)

### 3D location and depth

![3D location and depth](reports/interactive/previews/depth_3d.png)

[Interactive HTML file](reports/interactive/depth_3d.html)

## Data source

The original source is [Kaggle — Alessandro Lo Bello](https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-earthquake-dataset-from-1990-2023), listed under CC0. This version uses [six public files attributed to the same dataset](https://github.com/mrchzrbd/Earthquake-Prediction/tree/59c2ec047480e01fb45dfa8a3a76b43576d8e6c1/Dataset). That repository's code and models are not part of this project.

Fixed URLs and hashes are recorded in the [manifest](data/source_manifest.json) and checked during download. Byte-for-byte equality with a direct Kaggle download has not been confirmed. Field definitions come from [USGS](https://earthquake.usgs.gov/data/comcat/data-eventterms.php/); method references and coastline licensing are in the [full report](docs/analysis.en.md) and [map folder](data/maps/README.md).

Folders: `notebooks` contains analysis code; `data` contains data and SQLite; `reports` contains results; `docs` contains the full reports; `sql` contains queries; and `src` contains shared helpers.
