# تحلیل زلزله‌های ثبت‌شده از ۱۹۹۰ تا ۲۰۲۳

**فارسی** | [English](README.en.md)

تهیه‌کننده: **shervin-farokhipour** · پروژهٔ پایان‌ترم تحلیل داده

[جواب سؤال‌ها](#answers) · [همهٔ نمودارها](#charts) · [گزارش کامل و کدها](docs/analysis.md)

توی این پروژه بررسی می‌کنم بزرگی زلزله‌ها چقدر بوده، کدوم کشورها و مکان‌ها ثبت بیشتری داشتن و تعداد رخدادهای ثبت‌شده در طول زمان چطور تغییر کرده. کار از شناخت و پاک‌سازی داده شروع می‌شه و به آمار توصیفی، گروه‌بندی، نقشه‌ها و آزمون‌های آماری می‌رسه. تحلیل با pandas، NumPy، SciPy و نمودارهای آماری انجام شده.

## چند نتیجهٔ اصلی

| مورد | نتیجه |
|---|---:|
| دادهٔ خام | ۳٬۴۴۵٬۷۵۱ ردیف و ۱۲ ستون |
| دادهٔ پاک‌شده | ۳٬۳۴۴٬۷۵۰ ردیف و ۲۴ ستون، شامل ستون‌های ساخته‌شده |
| بازهٔ واقعی | ۱ ژانویهٔ ۱۹۹۰ تا ۲۹ ژوئیهٔ ۲۰۲۳، UTC |
| میانگین / میانهٔ بزرگی | ۱٫۷۸ / ۱٫۴۶ |
| بیشترین بزرگی | ۹٫۱ |
| بیشترین ثبت با برچسب کشور مشخص | آمریکا؛ ۲٬۶۹۹٬۱۸۷ رخداد |

«ثبت بیشتر» به پوشش شبکهٔ ثبت هم بستگی داره و رتبه‌بندی خطر واقعی کشورها نیست. بزرگی با شدت خسارت فرق داره و نام نزدیک‌ترین مکان، مرز شهر رو مشخص نمی‌کنه.

## از کجا شروع کنم؟

**برای دیدن پروژه، [نوت‌بوک اصلی](notebooks/earthquake_analysis.ipynb) رو باز کن:** بخش ۱۰ جواب هر ۱۲ سؤال رو کنار شکلش دارد؛ بخش ۱۳ هر ۳۰ جدول رو نشان می‌ده و بخش ۱۴ برای دیدن بقیه ردیف‌های جدول‌های بزرگه. ۳۱ شکل تحلیلی و ۳ نمودار تعاملی داخل نوت‌بوک هستند؛ نمودارهای تعاملی پیش‌نمایش ثابت هم دارند.

| فایل | کاربرد |
|---|---|
| [نوت‌بوک اصلی](notebooks/earthquake_analysis.ipynb) | همه جدول‌ها، ۱۲ جواب با شکل، نمودارها و کد کامل تحلیل |
| [آزمون‌های آماری](notebooks/statistical_tests.ipynb) | مطالعه و اجرای مرحله‌ای آزمون‌ها |
| [دیتابیس و SQL](notebooks/database_queries.ipynb) | SELECT، JOIN و GROUP BY در ژوپیتر |
| [راه‌اندازی Colab](notebooks/colab_start.ipynb) | راه‌اندازی با فایل دانلودشده از مخزن |
| [گزارش کامل فارسی](docs/analysis.md) | توضیح تمام مراحل، ۲۶ بخش کد، همهٔ نمودارها و جدول‌ها |
| [جدول جواب سؤال‌ها](reports/tables/question_answers.csv) | هر ۱۲ سؤال، پاسخ عددی و مسیر شاهد |

## دریافت پروژه از گیت‌هاب

از **Code → Download ZIP** استفاده کن و فایل را کامل استخراج کن، یا مخزن را با `git clone` بگیر. نام پوشهٔ استخراج‌شده معمولاً `earthquake_analysis-master` است.

کدها، نوت‌بوک‌ها، جدول‌ها و نمودارها در مخزن هستند. دادهٔ خام، Parquet و SQLite در گیت نگهداری نمی‌شوند؛ اول `download_data.py` و بعد `run_analysis.py` را اجرا کن تا آماده شوند. برای مطالعهٔ خروجی‌های ذخیره‌شده، نیازی به اجرای دوباره نیست.

اگر مخزن خصوصی باشد، دریافت فایل‌ها نیاز به ورود با حساب دارای دسترسی دارد.

## نصب و اجرا

Python 3.11 پیشنهاد می‌شه. ZIP را کامل باز کن و ترمینال را داخل پوشه‌ای باز کن که `requirements.txt` در آن قرار دارد. روی ویندوز، بدون نیاز به فعال‌سازی محیط:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe download_data.py
.venv\Scripts\python.exe run_analysis.py
```

اگر فایل خام از قبل موجود باشد، اسکریپت دانلود دوباره دریافتش نمی‌کند. دریافت اولیه اینترنت می‌خواهد؛ تحلیل بعد از آماده‌شدن داده، محلی اجرا می‌شه. اجرای کامل، خروجی‌ها را بازسازی می‌کنه و فایل خام را تغییر نمی‌ده.

روی macOS یا Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python download_data.py
.venv/bin/python run_analysis.py
```

برای اجرای سلولی، نوت‌بوک اصلی را در Jupyter یا VS Code باز کن، کرنل همین محیط را انتخاب کن و **Restart Kernel and Run All** را بزن. برای نصب محیط Jupyter در ویندوز:

```powershell
.venv\Scripts\python.exe -m pip install notebook
.venv\Scripts\python.exe -m notebook
```

برای اجرای نوت‌بوک‌های SQL و آزمون‌های آماری، اول داده را دریافت کن و تحلیل اصلی را اجرا کن تا Parquet و SQLite ساخته شوند. اجرای چند میلیون ردیف به حافظه و فضای کافی نیاز دارد. راهنمای [Colab](notebooks/colab_start.ipynb) موجوده؛ اجرای واقعی ابری هنوز تأیید نشده.

## اپ و API

بعد از آماده‌شدن داده و دیتابیس، هرکدام را در ترمینال جدا اجرا کن:

```powershell
.venv\Scripts\python.exe -m streamlit run app.py
.venv\Scripts\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8000
```

اپ Streamlit پنج صفحه برای خلاصه، رخدادها، آزمون‌ها، کیفیت و نمودارها دارد. مستندات API بعد از اجرای آن در [localhost:8000/docs](http://127.0.0.1:8000/docs) باز می‌شود. مسیرهای `/health`، `/summary`، `/countries`، `/years` و `/events` فقط خواندنی‌اند.

خلاصه‌های SQLite کل دادهٔ پاک‌شده را پوشش می‌دهند. جدول جزئیات `events` و فیلترهای رخداد اپ/API شامل **۱۹۸٬۴۸۴ رخداد با بزرگی حداقل ۴٫۵** هستند. همهٔ ردیف‌های پاک‌شده در Parquet می‌مانند. [جزئیات دیتابیس و روش‌ها](docs/analysis.md)

<a id="answers"></a>
## جواب سؤال‌های پروژه

| سؤال | پاسخ و شاهد |
|---|---|
| Q01 — چند رخداد و چه بازه‌ای داریم؟ | فایل خام 3,445,751 سطر داشت. بعد از مراحل ثبت‌شده 3,344,750 زلزله باقی موند؛ از 1990-01-01 00:22:33.990000+00:00 تا 2023-07-29 11:08:57.884000+00:00. سال‌های مرزی در مقایسه اصلی حذف شدند. [جدول شاهد](reports/tables/yearly.csv) · [نمودار](reports/figures/07_yearly_trends.png) |
| Q02 — بزرگی زلزله‌ها چقدر بوده؟ | میانگین بزرگی 1.780 و میانه 1.460 بود. این بزرگی ثبت‌شده است، نه شدت خسارت. [جدول شاهد](reports/tables/descriptive_statistics.csv) · [نمودار](reports/figures/04_magnitude_histogram.png) |
| Q03 — بزرگ‌ترین رخداد کجا و چه زمانی بود؟ | بالاترین بزرگی فایل 9.10 است؛ 2004 Sumatra - Andaman Islands Earthquake در 2004-12-26 00:58:53.450000+00:00. رخدادهای هم‌اندازه هم در جدول بررسی می‌شن. [جدول شاهد](reports/tables/largest_events.csv) · [نمودار](reports/figures/18_large_earthquake_map.png) |
| Q04 — کدوم کشور بیشترین ثبت رو داشت؟ | بین برچسب‌های شناسایی‌شده، United States با 2,699,187 رخداد اول بود. 2.28% رخدادها کشور مشخص ندارند. جدول آستانه مشترک ۴٫۵ هم جدا آماده شده. [جدول شاهد](reports/tables/countries.csv) · [نمودار](reports/figures/05_country_counts.png) |
| Q05 — کدوم مکان نام‌برده‌شده بیشترین رخداد رو داشت؟ | Cobb در California با 231,215 رخداد مرتبط اول بود. این عدد رخداد در مرز شهر نیست. [جدول شاهد](reports/tables/nearby_places.csv) · [نمودار](reports/figures/06_nearby_places.png) |
| Q06 — تعداد ثبت‌ها در سال‌ها چطور تغییر کرده؟ | بیشترین تعداد در جدول همه بزرگی‌ها مربوط به 2020 با 171,490 رخداد است. تغییر تعداد، بدون بررسی پوشش ثبت، رشد واقعی زلزله را ثابت نمی‌کنه. [جدول شاهد](reports/tables/yearly.csv) · [نمودار](reports/figures/07_yearly_trends.png) |
| Q07 — کدوم ماه نرخ ثبت بالاتری داشت؟ | در بازه مقایسه‌ای، ماه 3 با 17.885 رخداد در روز بالاتر بود. این نتیجه اثبات رابطه فصل و زلزله نیست. [جدول شاهد](reports/tables/monthly.csv) · [نمودار](reports/figures/08_monthly_rates.png) |
| Q08 — بزرگی زلزله‌های کشورها چه فرقی داشت؟ | میانگین در داده مقایسه‌ای: Chile: 4.863; Indonesia: 4.847; Japan: 4.820. فرض‌ها و p آزمون‌ها در جدول آماری آمده؛ تعبیر آن‌ها اکتشافی است. [جدول شاهد](reports/tables/country_comparison.csv) · [نمودار](reports/figures/14_country_magnitude_boxplot.png) |
| Q09 — بیشتر زلزله‌ها در چه عمقی بودن؟ | گروه Shallow <=70 با 3,058,777 رخداد بیشترین تعداد را داشت. میانه عمق 7.997 کیلومتر است. [جدول شاهد](reports/tables/depth_groups.csv) · [نمودار](reports/figures/11_depth_and_scatter.png) |
| Q10 — عمق و بزرگی با هم رابطه دارن؟ | ضریب پیرسون در کل زوج‌های دارای داده 0.3596 است. در نمونه آزمون با آستانه ۴٫۵ و سال‌های میانی، ضریب 0.0069 بود؛ دامنه دو محاسبه فرق دارد و رابطه به انتخاب داده حساس است. همبستگی علت را مشخص نمی‌کنه. [جدول شاهد](reports/tables/correlation.csv) · [نمودار](reports/figures/12_correlation_heatmap.png) |
| Q11 — بزرگی در گروه‌های عمق چه فرقی داره؟ | میانگین هر گروه: Shallow <=70: 1.678; Intermediate 70-300: 2.712; Deep >300: 4.343. مقایسه توصیفی است؛ اندازه گروه‌ها برابر نیست. [جدول شاهد](reports/tables/depth_groups.csv) · [نمودار](reports/figures/13_depth_group_comparison.png) |
| Q12 — کدوم کشور سهم بالاتری از رخدادهای بزرگ داشت؟ | در گروه‌های حداقل ۱۰۰ رخدادی و آستانه مشترک، Panama با سهم 7.71% برای بزرگی حداقل ۶ اول بود. مخرج، رخدادهای حداقل ۴٫۵ همان بازه است. [جدول شاهد](reports/tables/strong_event_share.csv) · [نمودار](reports/figures/15_strong_event_share.png) |

## روش تحلیل و محدودیت‌ها

۱۶٬۸۶۹ تکرار دقیق، ۸۳٬۵۲۲ رخداد غیرزلزله و ۶۱۰ بزرگی دقیقاً برابر `-9.99` کنار گذاشته شدند. بقیهٔ بزرگی‌های منفی و عمق‌های منفی خودکار حذف نشدند. داده‌های پرت با IQR علامت خوردند؛ ۳۰ بزرگی بسیار منفی هم جدا ثبت شدند و بررسی حساسیت دارند.

آمار توصیفی شامل میانگین، میانه، چارک، واریانس، انحراف معیار، IQR، چولگی، کوواریانس و همبستگی است. مقایسهٔ اصلی روی سال‌های ۱۹۹۱ تا ۲۰۲۲ و بزرگی حداقل ۴٫۵ انجام شده؛ شمارش‌های کلی دامنهٔ جدا و مشخص دارند.

آزمون‌های t یک‌نمونه‌ای، Welch، Student، t زوجی، ANOVA، Mann–Whitney، Wilcoxon، KS دونمونه‌ای، کای‌دو، Pearson، Shapiro و Levene در گزارش آمده‌اند. جفت‌سازی با سال مشترک انجام شده و خانوادهٔ ۹ مقایسهٔ اصلی اصلاح Bonferroni دارد. جزئیات فرضیه‌ها و نتیجه‌ها در [جدول آزمون‌ها](reports/tables/statistical_tests.csv) و [نوت‌بوک آماری](notebooks/statistical_tests.ipynb) هستند.

- تعداد ثبت‌ها در کشورها و سال‌ها پوشش یکسانی ندارد؛ آستانهٔ مشترک این مشکل را کامل حل نمی‌کند.
- کشور از متن مکان استخراج شده؛ حدود ۲٫۲۸٪ نامشخص مانده و مرز دقیق شهر بررسی نشده.
- نوع مقیاس بزرگی مشخص نیست؛ همهٔ مقدارها را ریشتر یا Mw فرض نکردم. فلگ سونامی هم وقوع قطعی سونامی نیست.
- پس‌لرزه‌ها و ساختار زمانی می‌توانند استقلال آماری را نقض کنند؛ نتیجهٔ آزمون‌ها اکتشافی است. Student و ANOVA کلاسیک مقایسهٔ مشروط‌اند.
- این پروژه پیش‌بینی زلزله یا اثبات رابطهٔ علت‌ومعلولی انجام نمی‌دهد.

<a id="charts"></a>
## همهٔ نمودارها

برای سبک‌تر ماندن صفحه، گالری زیر بازشونده است. توضیح و کد هر نمودار در [گزارش کامل](docs/analysis.md#steps) قرار دارد.

<details>
<summary>نمایش همهٔ ۳۱ نمودار تحلیلی</summary>

![01_missing_before](reports/figures/01_missing_before.png)

![02_boxplots_outliers](reports/figures/02_boxplots_outliers.png)

![03_depth_transform](reports/figures/03_depth_transform.png)

![04_magnitude_histogram](reports/figures/04_magnitude_histogram.png)

![05_country_counts](reports/figures/05_country_counts.png)

![06_nearby_places](reports/figures/06_nearby_places.png)

![07_yearly_trends](reports/figures/07_yearly_trends.png)

![08_monthly_rates](reports/figures/08_monthly_rates.png)

![09_year_month_heatmap](reports/figures/09_year_month_heatmap.png)

![10_cumulative_events](reports/figures/10_cumulative_events.png)

![11_depth_and_scatter](reports/figures/11_depth_and_scatter.png)

![12_correlation_heatmap](reports/figures/12_correlation_heatmap.png)

![13_depth_group_comparison](reports/figures/13_depth_group_comparison.png)

![14_country_magnitude_boxplot](reports/figures/14_country_magnitude_boxplot.png)

![15_strong_event_share](reports/figures/15_strong_event_share.png)

![16_magnitude_bands](reports/figures/16_magnitude_bands.png)

![17_world_map](reports/figures/17_world_map.png)

![18_large_earthquake_map](reports/figures/18_large_earthquake_map.png)

![19_kde_qq](reports/figures/19_kde_qq.png)

![20_depth_magnitude_hexbin](reports/figures/20_depth_magnitude_hexbin.png)

![21_pairplot](reports/figures/21_pairplot.png)

![22_ecdf](reports/figures/22_ecdf.png)

![23_status_flags](reports/figures/23_status_flags.png)

![28_numeric_histograms](reports/figures/28_numeric_histograms.png)

![29_categorical_counts](reports/figures/29_categorical_counts.png)

![30_moving_average](reports/figures/30_moving_average.png)

![31_scaled_yearly_comparison](reports/figures/31_scaled_yearly_comparison.png)

![24_test_samples](reports/figures/24_test_samples.png)

![25_paired_tests](reports/figures/25_paired_tests.png)

![26_chi_square](reports/figures/26_chi_square.png)

![27_paired_qq](reports/figures/27_paired_qq.png)

</details>

## نمودارهای تعاملی

هر سه نمودار داخل [بخش ۸.۸ نوت‌بوک اصلی](notebooks/earthquake_analysis.ipynb) هم تعاملی هستند. نوت‌بوک رو در ژوپیتر باز کن و سلول‌ها رو به‌ترتیب اجرا کن تا زوم، اطلاعات نقطه‌ها و چرخش سه‌بعدی فعال باشند. اینجا در GitHub پیش‌نمایش ثابت نمایش داده می‌شه. برای دیدن نتایج لازم نیست فایل HTML را باز کنی؛ پیش‌نمایش‌های زیر و نوت‌بوک کافی هستند.

### روند سالانه

![روند سالانه](reports/interactive/previews/yearly.png)


### نقشهٔ جهان

![نقشهٔ جهان](reports/interactive/previews/world_map.png)


### موقعیت و عمق سه‌بعدی

![موقعیت و عمق سه‌بعدی](reports/interactive/previews/depth_3d.png)


## منبع داده

منبع اصلی [Kaggle — Alessandro Lo Bello](https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-earthquake-dataset-from-1990-2023) با برچسب CC0 است. دادهٔ این نسخه از [شش فایل عمومی با ارجاع به همان منبع](https://github.com/mrchzrbd/Earthquake-Prediction/tree/59c2ec047480e01fb45dfa8a3a76b43576d8e6c1/Dataset) دریافت شده؛ کد یا مدل‌های آن مخزن وارد پروژه نشده‌اند.

لینک ثابت و هش هر بخش در [manifest](data/source_manifest.json) ثبت شده و هنگام دانلود کنترل می‌شود. تطابق بایت‌به‌بایت با دانلود مستقیم Kaggle تأیید نشده است. منبع تعریف ستون‌ها [USGS](https://earthquake.usgs.gov/data/comcat/data-eventterms.php/) است؛ منابع روش‌ها و مجوز خطوط ساحلی در [گزارش کامل](docs/analysis.md) و [پوشهٔ نقشه](data/maps/README.md) آمده‌اند.

ساختار پروژه: `notebooks` برای کد تحلیلی، `data` برای داده‌ها و دیتابیس، `reports` برای نتیجه‌ها، `docs` برای گزارش کامل، `sql` برای کوئری‌ها و `src` برای تابع‌های مشترک است.
