[بازگشت به معرفی پروژه](../README.md)

# تحلیل زلزله‌های ثبت‌شده از ۱۹۹۰ تا ۲۰۲۳

**فارسی** | [English](analysis.en.md)

[مشاهده همه نمودارها و توضیح مراحل](#full-analysis) · [پاسخ سؤال‌ها](#answers) · [نمودارهای تعاملی](#interactive-previews)

توی این پروژه می‌خوام ببینم بزرگی زلزله‌ها چقدر بوده، کدوم کشورها و مکان‌ها رخداد بیشتری داشتن و تعداد ثبت‌ها در طول زمان چطور تغییر کرده. تحلیل با pandas، NumPy، SciPy و نمودارهای آماری انجام شده. کد هر مرحله داخل نوت‌بوک قابل دیدن و اجراست.

## از کجا شروع کنم؟

برای مطالعه و ارائه، از نوت‌بوک‌ها شروع کن:

| فایل | کاربرد |
|---|---|
| [نوت‌بوک اصلی](../notebooks/earthquake_analysis.ipynb) | کل تحلیل، پاک‌سازی، سؤال‌ها و نمودارها |
| [آزمون‌های آماری](../notebooks/statistical_tests.ipynb) | اجرای جداگانه و مرحله‌ای همان آزمون‌ها، بدون بازنویسی خروجی اصلی |
| [دیتابیس و SQL](../notebooks/database_queries.ipynb) | خواندن جدول‌ها، JOIN، GROUP BY و فیلترها در ژوپیتر |
| [راه‌اندازی Colab](../notebooks/colab_start.ipynb) | راهنمای اجرای پروژه در Colab؛ اجرای واقعی ابری بررسی نشده |

نوت‌بوک‌های آماری و SQL به دادهٔ پردازش‌شده و دیتابیس نیاز دارند. بعد از دریافت داده با `python download_data.py`، نوت‌بوک اصلی یا `python run_analysis.py` را اجرا کن تا این فایل‌ها ساخته شوند. لازم نیست برای مطالعه تحلیل، `app.py` یا `api.py` را باز کنی؛ این دو فایل برای امکانات Streamlit و FastAPI هستند.

فایل اصلی **`notebooks/earthquake_analysis.ipynb`** است. نسخه تحویلی خروجی سلول‌ها را دارد؛ می‌تونی هم بخونی و هم از اول اجرا کنی. فایل **`run_analysis.py`** همان کدهای نوت‌بوک است و مستقیم با پایتون هم اجرا می‌شه.

مخزن شامل کد، نوت‌بوک‌های دارای خروجی، جدول‌ها و نمودارهاست؛ دادهٔ خام، Parquet و SQLite در گیت نگهداری نمی‌شوند. نتیجه‌های ذخیره‌شده را می‌توان مستقیم مطالعه کرد. برای اجرای دوباره، اول `python download_data.py` و بعد `python run_analysis.py` را اجرا کن.

## چند نتیجه از همین داده

| مورد | نتیجه |
|---|---:|
| سطرهای خام | ۳٬۴۴۵٬۷۵۱ |
| زلزله‌های باقی‌مانده بعد از پاک‌سازی | ۳٬۳۴۴٬۷۵۰ |
| ستون‌های فایل خام | ۱۲ |
| ستون‌های فایل نهایی با ویژگی‌های ساخته‌شده | ۲۴ |
| بازه واقعی | ۱ ژانویه ۱۹۹۰ تا ۲۹ ژوئیه ۲۰۲۳، UTC |
| میانگین بزرگی | حدود ۱٫۷۸ |
| میانه بزرگی | ۱٫۴۶ |
| بیشترین بزرگی | ۹٫۱ |

تمام ۱۲ سؤال، پاسخ عددی و مسیر شاهد در `reports/tables/question_answers.csv` آمده. پاسخ‌ها در نوت‌بوک و اپ هم نمایش داده می‌شن. گزارش قابل خواندن بدون پایتون در `reports/report.html` است.

در کل ثبت‌های دارای برچسب کشور، آمریکا بیشترین تعداد را دارد؛ این نتیجه به پوشش شبکه ثبت وابسته است و رتبه‌بندی خطر واقعی کشورها نیست. جدول مقایسه با آستانه مشترک بزرگی ۴٫۵ جدا ذخیره شده. اسم مکان نزدیک رخداد هم با وقوع داخل مرز شهر یکی نیست.

## نصب و اجرا در ویندوز

Python 3.11 پیشنهاد می‌شه. ZIP را کامل باز کن؛ داخل ZIP اجرا نکن. در ترمینال به پوشه `earthquake_analysis` برو:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python download_data.py
python run_analysis.py
```

اگر PowerShell اجازه فعال‌سازی نداد، لازم نیست تنظیم امنیتی سیستم را تغییر بدی:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe download_data.py
.venv\Scripts\python.exe run_analysis.py
```

روی macOS یا Linux، فعال‌سازی با `source .venv/bin/activate` انجام می‌شه.

برای نوت‌بوک، آن را در VS Code با پشتیبانی Jupyter یا محیط Jupyter باز کن و کرنل همین محیط پایتون را انتخاب کن. اگر Jupyter نداری:

```text
python -m pip install notebook
python -m notebook
```

سپس **Restart Kernel and Run All** را بزن. اجرای دوباره جدول‌ها، نمودارها، گزارش HTML، دیتابیس و فایل پردازش‌شده را بازسازی می‌کنه؛ فایل خام تغییر نمی‌کنه. این یک تحلیل کامل چندمیلیونی است، پس از تمرین کوچک کلاس منابع بیشتری مصرف می‌کنه.

## Google Colab

نوت‌بوک **`notebooks/colab_start.ipynb`** راه‌اندازی مرحله‌به‌مرحله دارد:

1. از Code → Download ZIP فایل مخزن را بگیر و در Google Drive قرار بده.
2. `colab_start.ipynb` را در Colab باز کن و Drive را متصل کن.
3. مسیر ZIP را در سلول مربوطه بنویس و آن را داخل `/content` باز کن.
4. کتابخانه‌ها را نصب کن. اگر Colab بعد از تغییر NumPy درخواست Restart Runtime داد، ری‌استارت کن و سلول تعیین مسیر را دوباره اجرا کن.
5. تحلیل را اجرا کن یا نوت‌بوک اصلی را برای مطالعه و اجرای سلولی باز کن.

این نسخه با مسیرهای نسبی و کتابخانه‌های قابل نصب در Colab نوشته شده. راهنمای Colab ارائه شده؛ سازگاری آن در اجرای واقعی ابری تأیید نشده است. خاموش‌شدن Runtime فایل‌های `/content` را از بین می‌بره؛ برای نگه‌داشتن نتیجه آن را در Drive کپی کن.

## Streamlit

```text
streamlit run app.py
```

اپ پنج بخش دارد: خلاصه و جواب سؤال‌ها، بررسی رخدادها، آزمون‌ها، کیفیت داده و نمودارها. فیلترهای کشور، سال و بزرگی فقط در صفحه بررسی رخدادها فعال‌اند. جدول جزئیات این صفحه از SQLite و رخدادهای بزرگی حداقل ۴٫۵ می‌آد؛ خلاصه اصلی کل داده پاک‌شده را پوشش می‌ده.

برای نقشه و پراکندگی، حداکثر ۱۵٬۰۰۰ نقطه از نتیجه فیلتر با seed ثابت نشان داده می‌شه. تعداد و جدول دانلودی بر اساس تمام نتیجه فیلتر هستند. عنوان هر بخش محدوده‌اش را مشخص می‌کنه.

## FastAPI

```text
uvicorn api:app --host 127.0.0.1 --port 8000
```

صفحه مستندات تعاملی: [localhost:8000/docs](http://127.0.0.1:8000/docs).

| مسیر | کاربرد |
|---|---|
| `/health` | آماده‌بودن دیتابیس |
| `/summary` | تعداد کل داده پاک‌شده و محدوده SQL |
| `/countries` | خلاصه کشورها از کل داده |
| `/years` | خلاصه سال‌ها از کل داده |
| `/events` | جزئیات بزرگی حداقل ۴٫۵، با کشور، تاریخ و صفحه‌بندی |

مثال: [رخدادهای ژاپن با بزرگی حداقل ۶](http://127.0.0.1:8000/events?country=Japan&min_magnitude=6&limit=20).

API فقط خواندنی است. ورودی‌ها بررسی می‌شن، SQL پارامتری است و چیزی در اینترنت منتشر نمی‌شه.

## دیتابیس

`data/earthquakes.sqlite` بدون نصب MySQL قابل باز شدنه. انتخاب SQLite برای اجرای آسان روی سیستم شخصی و Colab بوده؛ کوئری‌ها همان JOIN و GROUP BY ساده‌اند.

| جدول | محدوده و کلید |
|---|---|
| `countries` | کشور/قلمرو و `country_id` |
| `locations` | منطقه و کلید خارجی کشور |
| `events` | ۱۹۸٬۴۸۴ رخداد با بزرگی حداقل ۴٫۵؛ کلید خارجی منطقه |
| `country_totals` | خلاصه **همه** ۳٬۳۴۴٬۷۵۰ زلزله پاک‌شده، شامل برچسب نامشخص |
| `yearly_totals` | خلاصه **همه** زلزله‌های پاک‌شده بر حسب سال |

برای کم‌حجم‌ماندن SQL، جزئیات زلزله‌های کوچک‌تر در آن تکرار نشده؛ داده کامل در `data/processed/earthquakes.parquet` موجوده. رابطه واقعی چندبه‌چند نداریم، بنابراین جدول واسط مصنوعی ساخته نشده. `event_id` شناسه داخلی پروژه است. نمونه کوئری‌ها در `sql/examples.sql` هستند.

## پاک‌سازی چه کار کرد؟

- ۱۶٬۸۶۹ سطر کاملاً تکراری کنار رفت.
- ۸۳٬۵۲۲ رخداد غیرزلزله از ادامه تحلیل جدا شد.
- ۶۱۰ مقدار دقیق `-9.99` در بزرگی به‌عنوان مقدار مشکوک نامعتبر کنار رفت؛ این تصمیم صریح پروژه است.
- بزرگی منفیِ دیگر و عمق منفی خودکار حذف نشدند.
- ۳۰ مقدار خیلی منفیِ باقی‌مانده (`-9` و `-5`) هنوز به تأیید منبع اصلی نیاز دارند. آن‌ها در جدول جدا ثبت شدند و آمار با و بدون بزرگی کمتر از `-3` برای بررسی حساسیت آمده؛ این آستانه مرز فیزیکی نیست.
- داده پرت با IQR علامت خورد، ولی رخداد واقعی بزرگ یا عمیق به خاطر پرت‌بودن حذف نشد.
- کشورها از برچسب متنی استخراج شدند. موارد مبهم و دریایی حدس زده نشدند؛ حدود ۲٫۲۸٪ نامشخص ماندند.
- مقدار گمشده فیزیکی با میانگین ساختگی پر نشد. اگر ورودی جایگزین مقدار ضروری نداشته باشه، دلیل حذف در گزارش ثبت می‌شه.

جدول تبدیل کشورها، مناطق حل‌نشده، کیفیت قبل و بعد و گزارش حذف‌ها همگی در `reports/tables` هستند. نام ستون `magnitudo` در تحلیل به `magnitude` تغییر کرده.

## آزمون‌های آماری

t یک‌نمونه‌ای، Welch و نسخه مستقل کلاسیک، t زوجی، ANOVA، Mann–Whitney، Wilcoxon، KS دونمونه‌ای، کای‌دو استقلال و برازش، پیرسون، Shapiro و Levene محاسبه شده‌اند. Q–Q و نمودارهای مربوطه هم موجودند.

برای آزمون زوجی، میانگین کشورها در **سال مشترک** جفت شده؛ ردیف‌های دلخواه جفت نشده‌اند. برای مقایسه رخدادها، حداکثر ۱۰۰۰ نمونه ثابت از هر کشور و بازه مشترک استفاده شده. فرض صفر، فرض مقابل، حجم نمونه، آماره، p-value و نتیجه اصلاح Bonferroni در جدول ذخیره شده‌اند.

نرمالیت و برابری واریانس بعضی گروه‌ها برقرار نیست. Student و ANOVA کلاسیک به‌عنوان مقایسه مشروط ثبت شده‌اند و نتیجه اصلی نیستند. استقلال رخدادها و سال‌ها هم به علت پس‌لرزه و ساختار زمانی تضمین نشده؛ تمام استنباط‌ها اکتشافی‌اند.

موارد نامناسب با دلیل ثبت شده‌اند: Z میانگین چون انحراف معیار جامعه معلوم نیست؛ A/B چون مداخله تصادفی نداریم؛ KS یک‌نمونه‌ای چون توزیع مرجع با پارامتر ازقبل‌معلوم نداریم. این‌ها به‌زور روی داده اجرا نشده‌اند.

## نمودارها

۳۱ فایل شکل شامل هیستوگرام، KDE، میله‌ای افقی و عمودی، دایره‌ای، خطی، تجمعی، میانگین متحرک، جعبه‌ای، ویولن، پراکندگی، چگالی دوبعدی، ECDF، هیت‌مپ، Pair Plot، Q–Q، نقشه Basemap و شکل‌های آزمون‌ها ساخته می‌شه. بعضی فایل‌ها چند نمودار کنار هم دارند.

سه نمودار تعاملیِ روند سالانه، نقشه جهان و پراکندگی سه‌بعدی داخل بخش ۸.۸ نوت‌بوک نمایش داده می‌شن. نسخه جدا برای مرورگر هم در `reports/interactive` ذخیره می‌شه و بدون اینترنت قابل نمایش است. نقشه تعاملی از طول و عرض جغرافیایی و خطوط ساحلی محلیِ Basemap استفاده می‌کنه؛ فایل نقشه‌ای از اینترنت نمی‌گیره. دو نقشه ثابت Basemap هم جدا موجودند. نمودار شمعی، ROC و ماتریس خطا به این مسئله ربط ندارند و اضافه نشده‌اند. نمودارها عنوان و واحد دارند و توضیحشان در نوت‌بوک است.

## پوشه‌ها

```text
earthquake_analysis/
  README.md               توضیحات فارسی پروژه
  README.en.md            توضیحات انگلیسی پروژه
  notebooks/              تحلیل اصلی، آزمون‌های آماری، SQL و راه‌اندازی Colab
  src/helpers.py          چند تابع ساده مشترک
  src/maps.py             نقشه تعاملی بدون اینترنت
  src/report.py           گزارش HTML از نتیجه همان اجرا
  data/raw/               داده خام فشرده
  data/maps/              خطوط ساحلی نقشه تعاملی
  data/processed/         تمام داده پاک‌شده
  data/earthquakes.sqlite  دیتابیس تحلیلی
  data/source_manifest.json
  reports/tables/         آمار، کیفیت، آزمون‌ها و جواب سؤال‌ها
  reports/figures/        شکل‌های PNG
  reports/interactive/    نمودارهای HTML
  reports/report.html     گزارش خواندنی بدون پایتون
  sql/examples.sql
  tests/
  app.py
  api.py
  run_analysis.py
  download_data.py
  verify_outputs.py
  requirements.txt
```

## منبع داده و انتشار در GitHub

منبع اصلی [Kaggle — Alessandro Lo Bello](https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-earthquake-dataset-from-1990-2023) با برچسب مجوز CC0 است. داده مورد استفاده شامل شش فایل از [نسخه عمومی تقسیم‌شده](https://github.com/mrchzrbd/Earthquake-Prediction/tree/59c2ec047480e01fb45dfa8a3a76b43576d8e6c1/Dataset) دریافت شد. صاحب آن مخزن منبع را همین Kaggle معرفی کرده؛ کد یا مدل‌های آن مخزن وارد پروژه نشده‌اند.

لینک ثابت، اندازه و SHA-256 هر بخش در manifest ثبت شده. تطابق بایت‌به‌بایت با فایل دانلودی Kaggle تأیید نشده. `download_data.py` هنگام دریافت مجدد، هش همین نسخه ثابت را کنترل می‌کنه.

داده‌های بزرگ، دیتابیس و خروجی‌های حجیم در `.gitignore` هستند تا اشتباهی وارد مخزن معمولی GitHub نشن. برای GitHub کد، نوت‌بوک، README و خروجی‌های سبک را قرار بده؛ دریافت داده از طریق اسکریپت انجام می‌شه.

منابع تعریف و روش:

- [USGS — تعریف ستون‌های کاتالوگ](https://earthquake.usgs.gov/data/comcat/data-eventterms.php/)
- [USGS — روش‌ها و بزرگی منفی](https://www.usgs.gov/science/faqs/methods-and-analysis)
- [SciPy — Wilcoxon](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html)
- [SciPy — KS](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kstest.html)
- [Basemap — نمونه‌های رسم نقشه](https://matplotlib.org/basemap/stable/users/examples.html)

توجه: نوع مقیاس بزرگی در فایل جدا نشده؛ همه مقدارها را ریشتر یا Mw فرض نکردم. فلگ سونامی هم وقوع واقعی سونامی را ثابت نمی‌کنه. این پروژه تحلیل داده ثبت‌شده است، نه پیش‌بینی زلزله یا نقشه قطعی خطر.

<!-- FULL_ANALYSIS -->

<a id="full-analysis"></a>
## گزارش کامل تحلیل و نمودارها

این بخش، توضیح‌های نوت‌بوک و تمام ۳۱ شکل ذخیره‌شده را کنار کد مربوط به همان مرحله نشان می‌دهد. کد هر مرحله داخل قسمت بازشونده است تا صفحه شلوغ نشه. جواب‌های پایین از داده همین نسخه ساخته شده‌اند.

- [جواب ۱۲ سؤال](#answers)
- [مراحل تحلیل، توضیح‌ها و کد](#steps)
- [نمودارهای تعاملی و پیش‌نمایش](#interactive-previews)
- [جدول‌های خروجی](#output-tables)

README و پیش‌نمایش‌های تعاملی، مستندات نسخه همراه‌اند. اگر داده یا کد را تغییر بدی، نتیجه جدید را از نوت‌بوک و گزارش HTML بازسازی‌شده بخون؛ اعداد README و پیش‌نمایش‌ها هم باید با نسخه جدید هماهنگ شوند.

<a id="answers"></a>
### جواب سؤال‌ها

#### Q01 — چند رخداد و چه بازه‌ای داریم؟

فایل خام 3,445,751 سطر داشت. بعد از مراحل ثبت‌شده 3,344,750 زلزله باقی موند؛ از 1990-01-01 00:22:33.990000+00:00 تا 2023-07-29 11:08:57.884000+00:00. سال‌های مرزی در مقایسه اصلی حذف شدند.

[جدول شاهد](../reports/tables/yearly.csv) · [نمودار](../reports/figures/07_yearly_trends.png)

#### Q02 — بزرگی زلزله‌ها چقدر بوده؟

میانگین بزرگی 1.780 و میانه 1.460 بود. این بزرگی ثبت‌شده است، نه شدت خسارت.

[جدول شاهد](../reports/tables/descriptive_statistics.csv) · [نمودار](../reports/figures/04_magnitude_histogram.png)

#### Q03 — بزرگ‌ترین رخداد کجا و چه زمانی بود؟

بالاترین بزرگی فایل 9.10 است؛ 2004 Sumatra - Andaman Islands Earthquake در 2004-12-26 00:58:53.450000+00:00. رخدادهای هم‌اندازه هم در جدول بررسی می‌شن.

[جدول شاهد](../reports/tables/largest_events.csv) · [نمودار](../reports/figures/18_large_earthquake_map.png)

#### Q04 — کدوم کشور بیشترین ثبت رو داشت؟

بین برچسب‌های شناسایی‌شده، United States با 2,699,187 رخداد اول بود. 2.28% رخدادها کشور مشخص ندارند. جدول آستانه مشترک ۴٫۵ هم جدا آماده شده.

[جدول شاهد](../reports/tables/countries.csv) · [نمودار](../reports/figures/05_country_counts.png)

#### Q05 — کدوم مکان نام‌برده‌شده بیشترین رخداد رو داشت؟

Cobb در California با 231,215 رخداد مرتبط اول بود. این عدد رخداد در مرز شهر نیست.

[جدول شاهد](../reports/tables/nearby_places.csv) · [نمودار](../reports/figures/06_nearby_places.png)

#### Q06 — تعداد ثبت‌ها در سال‌ها چطور تغییر کرده؟

بیشترین تعداد در جدول همه بزرگی‌ها مربوط به 2020 با 171,490 رخداد است. تغییر تعداد، بدون بررسی پوشش ثبت، رشد واقعی زلزله را ثابت نمی‌کنه.

[جدول شاهد](../reports/tables/yearly.csv) · [نمودار](../reports/figures/07_yearly_trends.png)

#### Q07 — کدوم ماه نرخ ثبت بالاتری داشت؟

در بازه مقایسه‌ای، ماه 3 با 17.885 رخداد در روز بالاتر بود. این نتیجه اثبات رابطه فصل و زلزله نیست.

[جدول شاهد](../reports/tables/monthly.csv) · [نمودار](../reports/figures/08_monthly_rates.png)

#### Q08 — بزرگی زلزله‌های کشورها چه فرقی داشت؟

میانگین در داده مقایسه‌ای: Chile: 4.863; Indonesia: 4.847; Japan: 4.820. فرض‌ها و p آزمون‌ها در جدول آماری آمده؛ تعبیر آن‌ها اکتشافی است.

[جدول شاهد](../reports/tables/country_comparison.csv) · [نمودار](../reports/figures/14_country_magnitude_boxplot.png)

#### Q09 — بیشتر زلزله‌ها در چه عمقی بودن؟

گروه Shallow <=70 با 3,058,777 رخداد بیشترین تعداد را داشت. میانه عمق 7.997 کیلومتر است.

[جدول شاهد](../reports/tables/depth_groups.csv) · [نمودار](../reports/figures/11_depth_and_scatter.png)

#### Q10 — عمق و بزرگی با هم رابطه دارن؟

ضریب پیرسون در کل زوج‌های دارای داده 0.3596 است. در نمونه آزمون با آستانه ۴٫۵ و سال‌های میانی، ضریب 0.0069 بود؛ دامنه دو محاسبه فرق دارد و رابطه به انتخاب داده حساس است. همبستگی علت را مشخص نمی‌کنه.

[جدول شاهد](../reports/tables/correlation.csv) · [نمودار](../reports/figures/12_correlation_heatmap.png)

#### Q11 — بزرگی در گروه‌های عمق چه فرقی داره؟

میانگین هر گروه: Shallow <=70: 1.678; Intermediate 70-300: 2.712; Deep >300: 4.343. مقایسه توصیفی است؛ اندازه گروه‌ها برابر نیست.

[جدول شاهد](../reports/tables/depth_groups.csv) · [نمودار](../reports/figures/13_depth_group_comparison.png)

#### Q12 — کدوم کشور سهم بالاتری از رخدادهای بزرگ داشت؟

در گروه‌های حداقل ۱۰۰ رخدادی و آستانه مشترک، Panama با سهم 7.71% برای بزرگی حداقل ۶ اول بود. مخرج، رخدادهای حداقل ۴٫۵ همان بازه است.

[جدول شاهد](../reports/tables/strong_event_share.csv) · [نمودار](../reports/figures/15_strong_event_share.png)

<a id="steps"></a>
### مراحل تحلیل، توضیح‌ها و کد

### تحلیل زلزله‌های ثبت‌شده از ۱۹۹۰ تا ۲۰۲۳
پروژه پایان‌ترم تحلیل داده

توی این پروژه می‌خوام ببینم بزرگی زلزله‌ها چقدر بوده، کدوم کشورها و مکان‌ها رخداد بیشتری داشتن و الگوی ثبت زلزله‌ها در طول زمان چطور تغییر کرده. اول کیفیت داده رو بررسی می‌کنم و بعد به سؤال‌ها جواب می‌دم.

منظور از بزرگی، ستون `magnitudo` است. شدت احساس‌شده، خسارت و پیش‌بینی زلزله از این ستون به‌تنهایی به دست نمی‌آد.

منبع اصلی: [Kaggle](https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-earthquake-dataset-from-1990-2023).
فایل همراه از نسخه عمومی تقسیم‌شده همان داده دریافت شده؛ جزئیات و هش فایل‌ها در `data/source_manifest.json` هست. تطابق بایت‌به‌بایت با دانلود مستقیم Kaggle تأیید نشده.

ترتیب کار: ۱) بارگذاری ۲) شناخت داده ۳) پاک‌سازی ۴) مکان‌ها و دیتابیس ۵) آمار توصیفی ۶) سؤال‌ها و نمودارها ۷) آزمون‌های مرتبط ۸) جمع‌بندی.

برای اجرای کامل، ZIP پروژه رو باز کن، کتابخانه‌ها رو طبق README نصب کن و از **Restart Kernel and Run All** استفاده کن. داده کامل بررسی می‌شه؛ نمونه‌گیری فقط برای بعضی نمودارها و آزمون‌های مشخصه.

##### سؤال‌ها و راه جواب دادن به آن‌ها
| سؤال | ستون‌ها | روش | نمودار | چیزی که می‌فهمم |
|---|---|---|---|---|
| Q01: چند رخداد و چه بازه‌ای داریم؟ | date, event_id | شمارش و کمینه/بیشینه زمان | روند سالانه | اندازه و پوشش فایل |
| Q02: بزرگی‌ها چقدر بودن؟ | magnitude | میانگین، میانه و توزیع | هیستوگرام | بزرگی معمول و پراکندگی |
| Q03: بزرگ‌ترین رخداد کجا بود؟ | magnitude, date, place | مرتب‌سازی و nlargest | نقشه رخدادهای بزرگ | محل و زمان بیشینه |
| Q04: کدوم کشور ثبت بیشتری داشت؟ | country, magnitude, year | groupby و شمارش با دو دامنه | میله‌ای افقی | رتبه ثبت‌ها، با محدودیت پوشش |
| Q05: کدوم مکان نزدیک بیشتر نام برده شده؟ | place, region, country | استخراج متن و groupby | میله‌ای افقی | مکان نام‌برده‌شده، نه مرز شهر |
| Q06: ثبت‌ها در سال‌ها چطور تغییر کردن؟ | year, magnitude | شمارش و میانگین سالانه | خطی | روند کاتالوگ |
| Q07: کدوم ماه نرخ بیشتری داشت؟ | month, date | شمارش تقسیم بر تعداد روز | میله‌ای | نرخ ثبت ماهانه |
| Q08: بزرگی کشورها چه فرقی داشت؟ | country, magnitude | آمار گروهی و آزمون‌های مرتبط | جعبه‌ای | اختلاف مشاهده‌شده و محدودیت آن |
| Q09: بیشتر رخدادها در چه عمقی بودن؟ | depth, depth_group | میانه و شمارش گروه‌ها | هیستوگرام | عمق معمول |
| Q10: عمق و بزرگی رابطه دارن؟ | depth, magnitude | همبستگی و پیرسون | پراکندگی و هیت‌مپ | جهت و اندازه ارتباط |
| Q11: بزرگی گروه‌های عمق چه فرقی داشت؟ | depth_group, magnitude | میانگین و میانه گروهی | جعبه‌ای و ویولن | مقایسه توصیفی گروه‌ها |
| Q12: سهم رخداد بزرگ کجا بیشتر بود؟ | country, strong, magnitude | نسبت شمارش‌ها با مخرج مشخص | میله‌ای افقی | سهم بزرگی حداقل ۶ بین رخدادهای حداقل ۴٫۵ |

#### ۱. کتابخانه‌ها و مسیرها
اینجا کتابخانه‌ها رو وارد می‌کنم. مسیرها نسبی‌اند تا پروژه روی سیستم دیگه هم اجرا بشه. عدد ثابت نمونه‌گیری باعث می‌شه هر بار همون نمونه رو ببینیم. عنوان نمودارها انگلیسیه تا متن فارسی روی نمودار به‌هم نریزه؛ توضیح‌ها فارسی هستند.

<details>
<summary>کد این مرحله — سلول 2</summary>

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

#### ۲. خواندن داده
نسخه خام رو دست نمی‌زنم. بعد از خوندن، تعداد سطرها و چند ردیف اول رو می‌بینم. `df_raw` نسخه اولیه است و تغییرها روی `df` انجام می‌شه. فایل فشرده CSV مستقیم با pandas باز می‌شه.

<details>
<summary>کد این مرحله — سلول 4</summary>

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

#### ۳. شناخت ستون‌ها و کیفیت اولیه
هر سطر یک رخداد لرزه‌ای ثبت‌شده است؛ ممکنه همه رخدادها زلزله طبیعی نباشن. زمان بر حسب میلی‌ثانیه از مبدأ Unix است و تحلیل زمانی با UTC انجام می‌شه. `state` لزوماً کشور نیست و `place` ممکنه نزدیک‌ترین مکان نام‌برده‌شده باشه.

فلگ `tsunami` به معنی وقوع قطعی سونامی نیست. امتیاز `significance` هم خودش از عواملی از جمله بزرگی ساخته می‌شه؛ پس همبستگی آن با بزرگی، یک کشف مستقل یا رابطه علت‌ومعلولی نیست. [تعریف ستون‌ها در USGS](https://earthquake.usgs.gov/data/comcat/data-eventterms.php/).

<details>
<summary>کد این مرحله — سلول 6</summary>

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

**خروجی این مرحله:**

| column | meaning | type_and_unit |
|---|---|---|
| time | زمان | گسسته؛ میلی‌ثانیه از Unix |
| date | تاریخ رخداد | زمانی؛ UTC |
| place | توضیح مکان | متنی؛ شهر قطعی نیست |
| state | برچسب منطقه | اسمی؛ کشور یا ایالت یا منطقه |
| status | وضعیت بازبینی | اسمی |
| data_type | نوع رخداد | اسمی |
| tsunami | فلگ اطلاع‌رسانی سونامی | دودویی؛ وقوع واقعی سونامی نیست |
| significance | امتیاز اهمیت | عددی گسسته؛ امتیاز ترکیبی |
| magnitudo | بزرگی ثبت‌شده | عددی پیوسته با دقت محدود؛ نوع مقیاس در فایل نیست |
| depth | عمق | عددی پیوسته؛ کیلومتر نسبت به سطح مرجع |
| longitude | طول جغرافیایی | عددی پیوسته؛ درجه |
| latitude | عرض جغرافیایی | عددی پیوسته؛ درجه |

[جدول کامل](../reports/tables/data_dictionary.csv)

##### ۳.۱. تصویر اولیه داده‌های گمشده
این نمودار نشون می‌ده در هر ستون چند مقدار خالی داریم. خالی نبودن یک ستون به معنی درست بودن تمام مقادیرش نیست.

<details>
<summary>کد این مرحله — سلول 8</summary>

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

![01_missing_before](../reports/figures/01_missing_before.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/01_missing_before.png)

#### ۴. پاک‌سازی و ثبت دلیل تغییرها
اول نوع داده و تاریخ رو درست می‌کنم. فقط تکرار دقیق حذف می‌شه؛ چون شناسه اصلی رخداد نداریم، شباهت دو رخداد برای حذف کافی نیست. رخدادهای غیرزلزله جدا می‌شن.

مقدار دقیق `-9.99` در بزرگی رو به‌عنوان مقدار مشکوکِ نامعتبر کنار می‌ذارم و تعدادش رو گزارش می‌کنم. **بقیه بزرگی‌های منفی حذف نمی‌شن**؛ زلزله کوچک می‌تونه بزرگی منفی داشته باشه. عمق منفی هم خودکار حذف نمی‌شه چون به سطح مرجع بستگی داره. [USGS](https://www.usgs.gov/science/faqs/methods-and-analysis).

برای بزرگی، مختصات و تاریخِ مفقود عدد ساختگی نمی‌ذارم. رکورد بدون این اطلاعات از تحلیل اصلی کنار می‌ره. مقدار عمق یا فلگِ نامشخص، اگر وجود داشته باشه، خالی می‌مونه و فقط از تحلیل مرتبط کنار می‌ره.

<details>
<summary>کد این مرحله — سلول 10</summary>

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

**خروجی این مرحله:**

| reason | before | removed | after |
|---|---|---|---|
| حذف سطرهای کاملاً تکراری | 3445751 | 16869 | 3428882 |
| نگه‌داشتن رخدادهای برچسب‌خورده earthquake | 3428882 | 83522 | 3345360 |
| کنار گذاشتن بزرگی مشکوک -9.99؛ تصمیم مستند پروژه | 3345360 | 610 | 3344750 |
| حذف مقدار مفقود در ستون‌های ضروری | 3344750 | 0 | 3344750 |
| حذف مختصات خارج از بازه معتبر | 3344750 | 0 | 3344750 |

[جدول کامل](../reports/tables/cleaning_log.csv)

##### ۴.۱. بررسی داده پرت با IQR
اینجا داده پرت رو پیدا می‌کنم، ولی زلزله بزرگ یا عمیق رو فقط به خاطر فاصله از بقیه حذف نمی‌کنم. این رخدادها ممکنه مهم‌ترین بخش تحلیل باشن. هدف IQR علامت‌زدنه، نه حذف خودکار.

<details>
<summary>کد این مرحله — سلول 12</summary>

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

**خروجی این مرحله:**

| column | q1 | q3 | iqr | flagged | action |
|---|---|---|---|---|---|
| magnitude | 0.9 | 2.3 | 1.4 | 242735 | نگه‌داشتن؛ پرت آماری الزاماً خطا نیست |
| depth | 3.44 | 16.731 | 13.291 | 479632 | نگه‌داشتن؛ پرت آماری الزاماً خطا نیست |
| significance | 12.0 | 81.0 | 69 | 456512 | نگه‌داشتن؛ پرت آماری الزاماً خطا نیست |

[جدول کامل](../reports/tables/outlier_review.csv)

![02_boxplots_outliers](../reports/figures/02_boxplots_outliers.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/02_boxplots_outliers.png)

مقدارهای خیلی منفیِ باقی‌مانده هم جدا ثبت شدند: ۲۹ مقدار `-9` و یک مقدار `-5`. چون شناسه اصلی برای تأیید آن‌ها نداریم، آن‌ها را قطعی «زلزله معتبر» معرفی نمی‌کنم. در تحلیل اصلی نگه داشته شده‌اند و آمار بدون مقدارهای کمتر از `-3` هم در جدول حساسیت آمده. این آستانه صرفاً برای بررسی حساسیت انتخاب شده و مرز فیزیکی بزرگی نیست.

#### ۵. کشور و مکان نزدیک رخداد
برچسب‌های کشور و ایالت رو با یک جدول تبدیل یکسان می‌کنم. نگاشت کشور، انتساب متنی بر اساس کاتالوگه؛ مرز جغرافیایی دقیق یا خطر واقعی کشور رو مشخص نمی‌کنه. قلمروها با نام خودشون می‌مونن. مناطق نامشخص و دریایی هم جدا گزارش می‌شن.

از عبارت‌هایی مثل `12 km NNW of ...` اسم مکان نزدیک رو استخراج می‌کنم. عنوان نتیجه «مکان نام‌برده‌شده نزدیک رخداد» است؛ تعداد رخداد داخل مرز شهر نیست. جدول نگاشت ذخیره می‌شه تا بشه آن را بررسی کرد.

<details>
<summary>کد این مرحله — سلول 14</summary>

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

#### ۶. دیتابیس و ارتباط جدول‌ها
برای اینکه روی ویندوز و Colab بدون نصب سرور اجرا بشه از SQLite استفاده کردم. برای خواندن و تجمیع داده از SELECT، JOIN و GROUP BY استفاده شده. هر کشور چند منطقه و هر منطقه چند رخداد داره؛ رابطه واقعی چندبه‌چند نداریم، پس جدول واسط اضافه نمی‌سازم.

برای سبک ماندن دیتابیس، جدول جزئیات `events` فقط رخدادهای بزرگی حداقل ۴٫۵ در تمام بازه فایل را نگه می‌دارد. جدول‌های تجمیعی `country_totals` و `yearly_totals` همه زلزله‌های پاک‌شده را پوشش می‌دهند. داده کامل در CSV خام و Parquet پردازش‌شده باقی می‌ماند؛ این انتخاب فقط محدوده ذخیره جدول جزئیات SQL است.

کلیدها: `countries.country_id` ← `locations.country_id` و `locations.location_id` ← `events.location_id`. `event_id` شناسه داخلی پروژه است و شناسه رسمی کاتالوگ نیست.

<details>
<summary>کد این مرحله — سلول 16</summary>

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

#### ۷. آمار توصیفی، چولگی و مقیاس‌بندی
میانگین، میانه، چارک‌ها، دامنه، واریانس، انحراف معیار و IQR رو کنار هم می‌بینم. ضریب تغییرات برای مختصات یا میانگین نزدیک صفر تفسیر مناسبی نداره؛ برای بزرگی لگاریتمی و مختصات، این ضریب را خالی می‌گذارم. ضریب عمق هم باید با توجه به سطح مرجع خوانده شود.

جمع بزرگی زلزله‌ها، انرژی کل نیست؛ برای سؤال‌های پروژه تعداد رخداد رو جمع می‌کنم. تبدیل لگاریتمی و نرمال‌سازی فقط برای مقایسه شکل داده انجام می‌شن و جای مقادیر اصلی رو نمی‌گیرن.

<details>
<summary>کد این مرحله — سلول 18</summary>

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

**خروجی این مرحله:**

| variable | mean | median | std | iqr | skewness |
|---|---|---|---|---|---|
| magnitude | 1.78019 | 1.46 | 1.29339 | 1.4 | 0.98247 |
| depth | 23.4234 | 7.997 | 55.4107 | 13.291 | 6.61065 |
| significance | 74.7175 | 33 | 102.621 | 69 | 2.23855 |
| latitude | 37.2808 | 37.8593 | 20.5526 | 13.6855 | -1.60907 |
| longitude | -100.701 | -118.947 | 77.8271 | 30.8242 | 2.292 |

[جدول کامل](../reports/tables/descriptive_statistics.csv)

![03_depth_transform](../reports/figures/03_depth_transform.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/03_depth_transform.png)

#### ۸. سؤال‌ها و جدول‌های لازم
برای مقایسه زمانی، سال اول و آخر رو محافظه‌کارانه از مقایسه اصلی کنار می‌ذارم چون ممکنه پوشش ناقص باشه. برای مقایسه کشورها علاوه بر همه رخدادها، آستانه مشترک بزرگی ۴٫۵ رو هم بررسی می‌کنم. این کار اختلاف ثبت زلزله‌های کوچک رو کمتر وارد مقایسه می‌کنه، ولی کامل‌بودن کاتالوگ رو تضمین نمی‌کنه.

نمونه‌گیری برای شکل‌هاست؛ تعدادهای جدول‌ها از کل داده پاک‌شده محاسبه می‌شن.

<details>
<summary>کد این مرحله — سلول 20</summary>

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

##### ۸.۱. بزرگی زلزله‌ها و رخدادهای بزرگ
هیستوگرام شکل توزیع رو نشون می‌ده. خط میانگین و میانه کمک می‌کنه اثر رخدادهای بزرگ رو ببینیم. جدول کنار آن مشخص می‌کنه بزرگ‌ترین رخدادهای همین فایل کجا و چه زمانی بودن؛ این جدول لزوماً فهرست کامل بزرگ‌ترین زلزله‌های تاریخ نیست.

<details>
<summary>کد این مرحله — سلول 22</summary>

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

![04_magnitude_histogram](../reports/figures/04_magnitude_histogram.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/04_magnitude_histogram.png)

##### ۸.۲. کشورها و مکان‌های دارای بیشترین رخداد
نمودار اول همه زلزله‌های ثبت‌شده رو می‌شماره. نمودار دوم با بازه زمانی و آستانه بزرگی مشترک ساخته می‌شه. تعداد بیشتر در این فایل به‌تنهایی به معنی خطر بیشتر یا ثبت کامل همه رخدادها نیست.

<details>
<summary>کد این مرحله — سلول 24</summary>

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

![05_country_counts](../reports/figures/05_country_counts.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/05_country_counts.png)

![06_nearby_places](../reports/figures/06_nearby_places.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/06_nearby_places.png)

##### ۸.۳. تغییرات سالانه و ماهانه
تعداد ثبت‌شده، میانگین بزرگی و رخدادهای بزرگ رو جدا می‌بینم. افزایش تعداد ثبت‌ها می‌تونه از تغییر شبکه ثبت یا پوشش داده هم تأثیر بگیره. برای ماه‌ها تعداد روزهای هر ماه رو در نظر می‌گیرم؛ این نمودار به‌تنهایی دلیل فصلی‌بودن زلزله نیست.

<details>
<summary>کد این مرحله — سلول 26</summary>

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

![07_yearly_trends](../reports/figures/07_yearly_trends.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/07_yearly_trends.png)

![08_monthly_rates](../reports/figures/08_monthly_rates.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/08_monthly_rates.png)

![09_year_month_heatmap](../reports/figures/09_year_month_heatmap.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/09_year_month_heatmap.png)

![10_cumulative_events](../reports/figures/10_cumulative_events.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/10_cumulative_events.png)

##### ۸.۴. عمق و رابطه متغیرها
نمودار پراکندگی از یک نمونه ثابت ساخته شده تا نقاط روی هم نیفتن. ضریب همبستگی و جدول‌ها از کل داده در دسترس حساب می‌شن. ردیف فاقد عمق فقط از تحلیل عمق کنار می‌ره.

<details>
<summary>کد این مرحله — سلول 28</summary>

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

![11_depth_and_scatter](../reports/figures/11_depth_and_scatter.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/11_depth_and_scatter.png)

![12_correlation_heatmap](../reports/figures/12_correlation_heatmap.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/12_correlation_heatmap.png)

![13_depth_group_comparison](../reports/figures/13_depth_group_comparison.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/13_depth_group_comparison.png)

##### ۸.۵. مقایسه بزرگی کشورها و سهم رخدادهای بزرگ
نمودار سهم، مخرج مشخص داره: تعداد زلزله‌های با بزرگی حداقل ۶ تقسیم بر کل رخدادهای حداقل ۴٫۵ در سال‌های میانی. برای رتبه‌بندی سهم فقط گروه‌هایی با حداقل ۱۰۰ رخداد مقایسه‌ای رو نشان می‌دم تا یک گروه خیلی کوچک اول جدول قرار نگیره.

<details>
<summary>کد این مرحله — سلول 30</summary>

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

![14_country_magnitude_boxplot](../reports/figures/14_country_magnitude_boxplot.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/14_country_magnitude_boxplot.png)

![15_strong_event_share](../reports/figures/15_strong_event_share.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/15_strong_event_share.png)

![16_magnitude_bands](../reports/figures/16_magnitude_bands.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/16_magnitude_bands.png)

##### ۸.۶. نقشه با Basemap
نقشه اول یک نمونه ثابت از کل زلزله‌های پاک‌شده است؛ نقشه دوم تمام رخدادهای با بزرگی حداقل ۶ را دارد. رنگ نشان‌دهنده بزرگی است. این نقشه محل ثبت‌شده رخداد را نمایش می‌ده و نقشه پیش‌بینی خطر نیست.

<details>
<summary>کد این مرحله — سلول 32</summary>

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

![17_world_map](../reports/figures/17_world_map.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/17_world_map.png)

![18_large_earthquake_map](../reports/figures/18_large_earthquake_map.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/18_large_earthquake_map.png)

##### ۸.۷. چند نمایش تکمیلی
KDE، نمودار چندمتغیره، نمودار چگالی دوبعدی و Q–Q زاویه‌های دیگه‌ای از داده رو نشان می‌دن. Q–Q خطی‌تر به نرمال نزدیک‌تره، ولی این نمودار به‌تنهایی آزمون قطعی نیست. نمودار شمعی، ماتریس خطا و ROC کاربردی اینجا ندارن چون داده OHLC یا مدل طبقه‌بندی نداریم.

<details>
<summary>کد این مرحله — سلول 34</summary>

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

![19_kde_qq](../reports/figures/19_kde_qq.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/19_kde_qq.png)

![20_depth_magnitude_hexbin](../reports/figures/20_depth_magnitude_hexbin.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/20_depth_magnitude_hexbin.png)

![21_pairplot](../reports/figures/21_pairplot.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/21_pairplot.png)

![22_ecdf](../reports/figures/22_ecdf.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/22_ecdf.png)

![23_status_flags](../reports/figures/23_status_flags.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/23_status_flags.png)

##### ۸.۸. نمودارهای تعاملی با Plotly
هر سه نمودار پایین همین سلول داخل نوت‌بوک نمایش داده می‌شن. می‌تونی زوم کنی، روی نقطه‌ها بری و نمودار سه‌بعدی رو بچرخونی. دستور `show` نمایش داخل نوت‌بوک رو انجام می‌ده؛ `write_html` هم یک نسخه جدا برای بازکردن در مرورگر ذخیره می‌کنه.

در نقشه تعاملی برای سبک موندن فایل، نمونه مشخص استفاده می‌کنم. نمودار سه‌بعدی موقعیت و عمق رو نشان می‌ده؛ ارتفاعِ معکوس‌شده عمق، مدل زمین‌شناسی نیست. نقشه از طول و عرض جغرافیایی و خطوط ساحلی محلی استفاده می‌کنه.

برای تعامل، نوت‌بوک رو در ژوپیتر باز کن و سلول‌ها رو به‌ترتیب اجرا کن. پیش‌نمایش GitHub جای محیط اجرای ژوپیتر نیست. نسخه‌های HTML هم بدون اجرای پایتون و بدون اینترنت باز می‌شن.

پیش‌نمایش ثابت هر سه نمودار هم داخل خروجی سلول ذخیره می‌شه تا هنگام مطالعه در GitHub شکل دیده بشه. این پیش‌نمایش‌ها مربوط به نسخه داده همراه پروژه‌اند؛ نمودار تعاملی از اجرای همین سلول ساخته می‌شه.

<details>
<summary>کد این مرحله — سلول 36</summary>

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

##### ۸.۹. پوشش تک‌متغیره و مقایسه روندها
برای تمام ستون‌های عددیِ تحلیلی هیستوگرام می‌کشم؛ شناسه و زمان Unix را به‌عنوان اندازه‌گیری فیزیکی تفسیر نمی‌کنم. نمودار میانگین متحرک فقط نوسان ثبت ماهانه را نرم می‌کند. استانداردسازی روندها برای دیدن شکل تغییره و واحدها را یکسانِ فیزیکی نمی‌کند.

<details>
<summary>کد این مرحله — سلول 38</summary>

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

![28_numeric_histograms](../reports/figures/28_numeric_histograms.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/28_numeric_histograms.png)

![29_categorical_counts](../reports/figures/29_categorical_counts.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/29_categorical_counts.png)

![30_moving_average](../reports/figures/30_moving_average.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/30_moving_average.png)

![31_scaled_yearly_comparison](../reports/figures/31_scaled_yearly_comparison.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/31_scaled_yearly_comparison.png)

#### ۹. آزمون‌های آماری مرتبط با داده
آزمون‌ها را برای سؤال‌های مشخص اجرا می‌کنم. آستانه معنی‌داری ۰٫۰۵ است. نتیجه «رد نشدن فرض صفر» به معنی اثبات برابری نیست. عدد p به‌تنهایی اندازه یا اهمیت عملی تفاوت را نشان نمی‌ده.

زلزله‌ها ممکنه به خاطر پس‌لرزه‌ها و ساختار زمانی مستقل نباشن. نمونه‌گیری تصادفی این مشکل رو کامل حل نمی‌کنه. بنابراین این آزمون‌ها **تحلیل اکتشافی کاتالوگ** هستند و نتیجه قطعی درباره سازوکار زلزله یا تمام رخدادهای جهان نیستند. انتخاب سه کشور ژاپن، شیلی و اندونزی از قبل مشخصه؛ بر اساس p-value عوض نمی‌شه.

برای مقایسه رخدادها، از هر کشور حداکثر ۱۰۰۰ رکورد با بزرگی حداقل ۴٫۵ در سال‌های میانی می‌گیرم. نمونه واقعی آزمون و فرضیه هر ردیف ذخیره می‌شه.

<details>
<summary>کد این مرحله — سلول 40</summary>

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

**خروجی این مرحله:**

| test | sample_size | statistic | p_value | p_bonferroni | decision_adjusted |
|---|---|---|---|---|---|
| Shapiro - Japan | 1000 | 0.757221 | 6.21702e-36 |  | این ردیف جزو خانواده مقایسه‌های اصلی نیست |
| Shapiro - Chile | 1000 | 0.780383 | 1.35627e-34 |  | این ردیف جزو خانواده مقایسه‌های اصلی نیست |
| Shapiro - Indonesia | 1000 | 0.812223 | 1.48108e-32 |  | این ردیف جزو خانواده مقایسه‌های اصلی نیست |
| Levene | [1000, 1000, 1000] | 4.55898 | 0.0105454 |  | این ردیف جزو خانواده مقایسه‌های اصلی نیست |
| Welch independent t | [1000, 1000] | -3.00267 | 0.00270989 | 0.024389 | رد H0 پس از اصلاح ساده چندگانه |
| Student independent t | [1000, 1000] | -3.00267 | 0.00270938 |  | این ردیف جزو خانواده مقایسه‌های اصلی نیست |
| One-way ANOVA | [1000, 1000, 1000] | 4.92507 | 0.00732113 |  | این ردیف جزو خانواده مقایسه‌های اصلی نیست |
| Mann-Whitney U | [1000, 1000] | 465456 | 0.00682668 | 0.0614401 | پس از اصلاح، شواهد کافی برای رد H0 نداریم |
| Two-sample KS | [1000, 1000] | 0.067 | 0.0224387 | 0.201948 | پس از اصلاح، شواهد کافی برای رد H0 نداریم |
| One-sample t | 32 | -15.7474 | 2.43474e-16 | 2.19126e-15 | رد H0 پس از اصلاح ساده چندگانه |
| Shapiro paired differences | 32 | 0.957325 | 0.231743 |  | این ردیف جزو خانواده مقایسه‌های اصلی نیست |
| Paired t | 32 | -2.75981 | 0.00962197 | 0.0865978 | پس از اصلاح، شواهد کافی برای رد H0 نداریم |
| Wilcoxon paired | 32 | 137 | 0.0165329 | 0.148797 | پس از اصلاح، شواهد کافی برای رد H0 نداریم |
| Chi-square independence | 47099 | 15.6015 | 0.000409434 | 0.00368491 | رد H0 پس از اصلاح ساده چندگانه |
| Chi-square goodness of fit | 190519 | 934.482 | 2.38853e-193 | 2.14967e-192 | رد H0 پس از اصلاح ساده چندگانه |
| Pearson | 3000 | 0.0069336 | 0.704231 | 1 | پس از اصلاح، شواهد کافی برای رد H0 نداریم |

[جدول کامل](../reports/tables/statistical_tests.csv)

##### ۹.۱. شکل‌های مربوط به آزمون‌ها
نمودار توزیع کشورها، اختلاف‌های زوجی و جدول توافقی کمک می‌کنه کنار p-value خود داده رو هم ببینیم. جدول آزمون‌ها فرضیه، حجم نمونه و محدودیت هر نتیجه رو نگه می‌داره.

<details>
<summary>کد این مرحله — سلول 42</summary>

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

![24_test_samples](../reports/figures/24_test_samples.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/24_test_samples.png)

![25_paired_tests](../reports/figures/25_paired_tests.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/25_paired_tests.png)

![26_chi_square](../reports/figures/26_chi_square.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/26_chi_square.png)

![27_paired_qq](../reports/figures/27_paired_qq.png)

[بازکردن تصویر در اندازه اصلی](../reports/figures/27_paired_qq.png)

##### ۹.۲. آزمون‌هایی که به این مسئله نمی‌خورن
آزمون‌ها بر اساس نوع داده و شرایط مسئله انتخاب شده‌اند. دلیل استفاده‌نکردن از بعضی روش‌ها:

* **Z میانگین:** انحراف معیار معلومِ جامعه نداریم؛ جای آن t اجرا شد.
* **A/B آزمایشی:** این کاتالوگ گروه کنترل و تخصیص تصادفی نداره. دو کشور را A/B واقعی نام‌گذاری نمی‌کنم؛ مقایسه گروه‌ها با Welch، Mann–Whitney و کای‌دو انجام شد.
* **KS یک‌نمونه‌ای برای نرمالیت:** توزیع مرجع با پارامترهای ازقبل‌معلوم نداریم. برازش میانگین و انحراف معیار روی همین نمونه و استفاده از p معمول KS درست نیست. Shapiro و Q–Q برای این بخش استفاده شد.

نرمال‌سازیِ StandardScaler داده را لزوماً نرمال نمی‌کنه. PCA، مدل پیش‌بینی و Pipeline هم برای سؤال‌های این پروژه لازم نیستند و اضافه نشده‌اند.

منبع روش‌ها: [KS](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kstest.html)، [Wilcoxon](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html).

<details>
<summary>کد این مرحله — سلول 44</summary>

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

**خروجی این مرحله:**

| method | status | reason |
|---|---|---|
| t one sample | اجرا شد | میانگین سالانه در برابر مرجع مشخص |
| Independent t / Welch | اجرا شد | Welch نتیجه اصلی؛ Student مقایسه مشروط |
| Paired t | اجرا شد | سال مشترک، کلید جفت‌سازی واقعی |
| Z mean | کاربرد ندارد | انحراف معیار جامعه معلوم نیست |
| Chi-square independence and goodness of fit | اجرا شد | جدول کشور/بزرگی و نرخ ماهانه |
| ANOVA | مقایسه مشروط | فرض واریانس برابر و نرمالیت باید لحاظ شود |
| Mann-Whitney U | اجرا شد | دو نمونه مستقل |
| Wilcoxon | اجرا شد | اختلاف‌های زوجی با فرض تقارن |
| KS two sample | اجرا شد با محدودیت | گردشدگی مقادیر؛ p تقریبی |
| KS one sample | کاربرد ندارد | توزیع مرجع ازقبل‌مشخص نیست |
| A/B experiment | کاربرد ندارد | داده مشاهده‌ای و بدون مداخله تصادفی |
| Shapiro / Levene / Q-Q | اجرا شد | بررسی فرض‌ها |
| Multiple comparisons | اجرا شد | اصلاح ساده Bonferroni برای خانواده آزمون‌های اصلی |

[جدول کامل](../reports/tables/test_coverage.csv)

#### ۱۰. جواب سؤال‌ها بر اساس خروجی واقعی
اینجا برای هر سؤال، یک پاسخ کوتاه و مسیر شاهد می‌ذارم. «ثبت بیشتر» رو با «زلزله واقعی بیشتر» یا «خطر بیشتر» یکی نمی‌گیرم. جواب‌ها از متغیرهای همین اجرا ساخته می‌شن؛ عددی از قبل داخل متن قرار نداده‌ام.

<details>
<summary>کد این مرحله — سلول 46</summary>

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

#### ۱۱. جدول نهایی و ذخیره خروجی
این جدول مشخص می‌کنه هر ستون چه نوعی دارد، قبل و بعد چند مقدار خالی داشته و چه تغییری کرده. تاریخ، شناسه و دسته‌ها را مثل متغیر پیوسته وارد همه نمودارها نکردم. ستون‌های غیرعددی هم نمودار شمارش و جدول فراوانی دارند.

فایل پردازش‌شده برای اپ ذخیره می‌شه. داده خام، خروجی‌ها و کدها جدا هستند. جدول نهایی، آزمون‌ها، جواب سؤال‌ها و نمودارها همگی داخل `reports` قرار می‌گیرن.
گزارش HTML هم در پایان همین اجرا از جدول‌های تازه ساخته می‌شود.

<details>
<summary>کد این مرحله — سلول 48</summary>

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

**خروجی این مرحله:**

| variable | dtype | missing_after | treatment |
|---|---|---|---|
| time | int64 | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| place | string | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| status | category | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| tsunami | int64 | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| significance | int64 | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| data_type | category | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| magnitude | float64 | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| region | str | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| longitude | float64 | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| latitude | float64 | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| depth | float64 | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| date | datetime64[us, UTC] | 0 | نوع و اعتبار بررسی شد؛ تصمیم‌ها در cleaning_log |
| event_id | int64 | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| year | int16 | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| month | int8 | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| hour | int8 | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| strong | int8 | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| depth_group | category | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| magnitude_group | category | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| country | category | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| mapping_method | category | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| nearby_place | object | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| city_candidate | boolean | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |
| location_id | int64 | 0 | ستون مشتق‌شده؛ تعریف در نوت‌بوک |

[جدول کامل](../reports/tables/final_information.csv)

#### ۱۲. جمع‌بندی و محدودیت‌ها
جواب هر سؤال، عدد و نمودار خودش رو دارد. تفاوت میانگین و میانه، سهم رخدادهای بزرگ، عمق و پراکندگی مکانی رو از همین فایل بررسی کردم.

چیزهایی که باید موقع ارائه بگم:
* این یک کاتالوگ ثبت رخداده و میزان ثبت در زمان‌ها و کشورها یکسان نیست.
* نوع مقیاس بزرگی در ستون جدا نیامده؛ تمام مقدارها را «ریشتر» یا «Mw» نام‌گذاری نکردم.
* کشورها از برچسب مکانی استخراج شده‌اند؛ مناطق مبهم و دریایی حذف پنهان نشده‌اند.
* داده‌های پرتِ معتبر نگه داشته شدند و مقدارهای ضروری با میانگین مصنوعی پر نشدند.
* استقلال آماری به علت پس‌لرزه و ساختار زمانی محدود است. p-valueها اکتشافی‌اند و برای آزمون‌های اصلی اصلاح چندگانه هم گزارش شده.
* هیچ مدل پیش‌بینی زلزله، ادعای علت‌ومعلولی یا آزمایش A/B ساختگی اینجا نداریم.

برای ادامه می‌شه با شناسه اصلی کاتالوگ و مرزهای جغرافیایی، دقت مکان‌ها و تکرارهای احتمالی رو بهتر بررسی کرد. این کار جزو نسخه فعلی نیست.

اجرای اپ: `streamlit run app.py` — اجرای API: `uvicorn api:app --host 127.0.0.1 --port 8000`.
راهنمای اجرا در README است.

<a id="interactive-previews"></a>
### نمودارهای تعاملی و پیش‌نمایش

هر سه نمودار داخل [بخش ۸.۸ نوت‌بوک اصلی](../notebooks/earthquake_analysis.ipynb) هم تعاملی هستند. نوت‌بوک رو در ژوپیتر باز کن و سلول‌ها رو به‌ترتیب اجرا کن تا زوم، اطلاعات نقطه‌ها و چرخش سه‌بعدی فعال باشند. اینجا در GitHub پیش‌نمایش ثابت نمایش داده می‌شه. برای دیدن نتایج لازم نیست فایل HTML را باز کنی؛ پیش‌نمایش‌های زیر و نوت‌بوک کافی هستند.

#### روند سالانه تعاملی

![روند سالانه تعاملی](../reports/interactive/previews/yearly.png)


#### نقشه تعاملی جهان

![نقشه تعاملی جهان](../reports/interactive/previews/world_map.png)


#### موقعیت و عمق در سه بعد

![موقعیت و عمق در سه بعد](../reports/interactive/previews/depth_3d.png)


<a id="output-tables"></a>
### جدول‌های خروجی

جدول‌ها با UTF-8 ذخیره شده‌اند و نتیجه‌ها را می‌شه مستقل از نمودار بررسی کرد.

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


## ۱۳. همه جدول‌ها در همین نوت‌بوک
اینجا هر ۳۰ جدول پروژه رو یک‌جا می‌بینم؛ از کیفیت داده و پاک‌سازی تا آمار، آزمون‌ها و جواب سؤال‌ها. ستون‌های جدول‌ها و متن نتیجه‌ها مخفی نمی‌شن.

جدول‌های حداکثر ۱۰۰۰ ردیفی کامل نمایش داده می‌شن. سه جدول بزرگ‌تر یعنی مکان‌های نزدیک، نمونه مقیاس‌بندی و نمونه آزمون‌ها، فعلاً ۲۰ ردیف اول رو نشان می‌دن. تعداد کل کنارشان نوشته شده و همه ردیف‌ها در `all_tables` موجودند. در بخش بعد می‌شه هر بازه‌ای از این جدول‌ها رو داخل خود ژوپیتر دید؛ نمونه اولیه به معنی حذف بقیه داده نیست.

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


## ۱۴. دیدن بقیه ردیف‌های جدول داخل ژوپیتر
نام جدول رو از ستون `table_name` در فهرست بالا بردار و در سلول پایین بگذار. `start_row` شماره شروع از صفر است و `rows_per_page` تعداد ردیف‌های نمایشی. مثلاً برای صفحه بعد، `start_row` رو از ۰ به ۲۰ تغییر بده و فقط همین سلول رو اجرا کن.

همه ستون‌ها و متن کامل ردیف‌های انتخاب‌شده نمایش داده می‌شن. این کار فقط نمایش رو عوض می‌کنه و داده یا نتیجه تحلیل رو تغییر نمی‌ده. صفحه‌بندی هنگام اجرای ژوپیتر کار می‌کنه؛ صفحه GitHub فقط خروجی ذخیره‌شده رو نشان می‌ده.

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
