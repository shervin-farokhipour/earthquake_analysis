"""ساخت گزارش خواندنی از جدول‌های همان اجرای تحلیل."""
from html import escape
import re
import pandas as pd
from src.helpers import project_root


def readable(text):
    text = escape(str(text))
    return re.sub(
        r'\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2}:\d{2}(?:\.\d+)?\+00:00)?',
        lambda match: '<bdi dir="ltr" title="' + match.group() + '">' + match.group()[:10] + '</bdi>',
        text,
    )


def create_report(answers, overview):
    folder = project_root() / 'reports'
    sections = []
    for row in answers.itertuples():
        sections.append(f'''<section id="{row.id}"><h2>{row.id} — {escape(row.question)}</h2>
        <p>{readable(row.answer)}</p><img src="figures/{row.figure}" alt="{escape(row.question)}">
        <p class="source">جدول شاهد: <a href="tables/{row.table}">{row.table}</a></p></section>''')
    used = set(answers['figure'])
    gallery = []
    for path in sorted((folder / 'figures').glob('*.png')):
        if path.name not in used:
            gallery.append(f'<figure><img loading="lazy" src="figures/{path.name}" alt="{path.stem}"><figcaption dir="ltr">{path.stem}</figcaption></figure>')
    tests = pd.read_csv(folder / 'tables/statistical_tests.csv')
    columns = ['test', 'statistic', 'p_value', 'p_bonferroni', 'decision_adjusted']
    test_table = tests[columns].to_html(index=False, border=0, na_rep='—', float_format=lambda x: f'{x:.5g}')
    links = ''.join(f'<a href="#{row.id}">{row.id}</a>' for row in answers.itertuples())
    report = f'''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1"><title>گزارش تحلیل زلزله‌ها</title>
    <style>
    body{{font-family:Tahoma,Arial,sans-serif;background:#f4f6f7;color:#17212b;line-height:1.9;margin:0}}
    main{{max-width:1060px;margin:auto;padding:30px 20px}}h1{{font-size:30px}}h2{{font-size:23px}}
    header,section{{background:white;padding:28px;margin-bottom:24px;border-radius:8px}}
    img{{max-width:100%;height:auto}}.source,figcaption{{color:#475569;font-size:13px}}
    a{{color:#0f766e}}nav a{{margin-left:14px;display:inline-block}}bdi{{white-space:nowrap}}
    .table-wrap{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13px;width:100%}}
    td,th{{border:1px solid #d5dde3;padding:8px;overflow-wrap:anywhere}}
    @media(max-width:600px){{main{{padding:12px}}header,section{{padding:16px}}h1{{font-size:25px}}}}
    @media print{{body{{background:white}}section{{break-inside:avoid}}}}
    </style></head><body><main><header><p>پروژه پایان‌ترم تحلیل داده</p>
    <h1>زلزله‌ها کجا و با چه بزرگی ثبت شدن؟</h1>
    <p>اینجا جواب ۱۲ سؤال اصلی رو با عدد و نمودار آوردم. هر جواب به جدول خودش وصل شده تا بشه دوباره بررسیش کرد.</p>
    <p>فایل خام: {overview['raw_rows']:,} سطر و {overview['raw_columns']} ستون — داده پاک‌شده:
    {overview['clean_rows']:,} ردیف و {overview['clean_columns']} ستون، با ستون‌های ساخته‌شده.</p>
    <p>بازه: {readable(overview['date_min'])} تا {readable(overview['date_max'])}، UTC.</p>
    <p>کشور از برچسب مکانی استخراج شده. تعداد ثبت‌شده، خطر واقعی کشور یا تعداد قطعی همه زلزله‌های جهان نیست.</p>
    <nav>{links}<a href="#tests">آزمون‌ها</a><a href="#gallery">نمودارهای تکمیلی</a></nav></header>
    {''.join(sections)}
    <section id="tests"><h2>آزمون‌های آماری</h2>
    <p>فرضیه‌ها، حجم نمونه و محدودیت هر آزمون در جدول کامل آمده. این نتایج اکتشافی‌اند؛ استقلال رخدادها و سال‌ها تضمین نشده و p-value اهمیت عملی تفاوت را مشخص نمی‌کنه. Student و ANOVA کلاسیک مقایسه مشروط هستند.</p>
    <div class="table-wrap">{test_table}</div>
    <p><a href="tables/statistical_tests.csv">جدول کامل آزمون‌ها</a> — <a href="tables/test_coverage.csv">پوشش آزمون‌های استاد</a></p></section>
    <section id="gallery"><h2>نمودارهای تکمیلی</h2>
    <p>کد و توضیح نمودارها در نوت‌بوک است. شکل‌های دارای نمونه‌گیری، نمونه ثابت دارند؛ شمارش‌های اصلی از کل داده هستند.</p>{''.join(gallery)}</section>
    <section><h2>فایل‌های همراه</h2>
    <p><a href="../notebooks/earthquake_analysis.ipynb">نوت‌بوک</a> — <a href="tables/cleaning_log.csv">گزارش پاک‌سازی</a> —
    <a href="tables/final_information.csv">جدول نهایی</a> — <a href="interactive/world_map.html">نقشه تعاملی آفلاین</a> —
    <a href="interactive/yearly.html">روند سالانه</a> — <a href="interactive/depth_3d.html">نمودار سه‌بعدی</a></p>
    <p>منبع اصلی <a href="https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-earthquake-dataset-from-1990-2023">Kaggle</a> است؛ نسخه دریافت‌شده، تقسیم‌شده عمومی است و تطابق کامل با دانلود اصلی تأیید نشده. جزئیات در README و manifest است.</p></section>
    </main></body></html>'''
    (folder / 'report.html').write_text(report, encoding='utf-8')
