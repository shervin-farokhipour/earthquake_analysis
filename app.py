"""داشبورد ساده و قابل اجرا: streamlit run app.py"""
from pathlib import Path
import json
import sqlite3
import pandas as pd
import plotly.express as px
import streamlit as st
from src.maps import interactive_map

ROOT = Path(__file__).resolve().parent
TABLES = ROOT / 'reports/tables'
st.set_page_config(page_title='تحلیل زلزله‌ها', page_icon='🌍', layout='wide')
st.markdown('''<style>
h1,h2,h3,p,.stMarkdown { direction:rtl; text-align:right; }
h1,h2,h3,p,.stMarkdown,label,button { font-family:Tahoma,Arial,sans-serif; }
div[data-testid="stMetric"] { background:#e2e8f0; padding:16px; border-radius:8px; }
</style>''', unsafe_allow_html=True)


@st.cache_data
def table(name, modified_time):
    return pd.read_csv(TABLES / (name + '.csv'))


def load_table(name):
    path = TABLES / (name + '.csv')
    if not path.exists():
        st.error('یکی از جدول‌های تحلیل نیست؛ python run_analysis.py را اجرا کن.')
        st.stop()
    return table(name, path.stat().st_mtime)


@st.cache_data
def filtered_events(country, first_year, last_year, magnitude, modified_time):
    connection = sqlite3.connect(ROOT / 'data/earthquakes.sqlite')
    sql = '''SELECT e.*,l.region,c.country FROM events e
             JOIN locations l ON e.location_id=l.location_id
             JOIN countries c ON l.country_id=c.country_id
             WHERE e.year BETWEEN ? AND ? AND e.magnitude >= ?'''
    params = [first_year, last_year, magnitude]
    if country != 'همه':
        sql += ' AND c.country = ?'
        params.append(country)
    try:
        return pd.read_sql_query(sql, connection, params=params)
    finally:
        connection.close()


st.title('زلزله‌ها کجا و با چه بزرگی ثبت شدن؟')
st.caption('تحلیل کاتالوگ ۱۹۹۰–۲۰۲۳ | تعداد ثبت‌شده، بزرگی و عمق | داده واقعی و خروجی قابل بررسی')
overview_file = ROOT / 'reports/overview.json'
if not overview_file.exists():
    st.info('اول نوت‌بوک را کامل اجرا کن یا در پوشه پروژه دستور python run_analysis.py را بزن.')
    st.stop()
overview = json.loads(overview_file.read_text(encoding='utf-8'))
page = st.sidebar.radio('بخش‌های پروژه', ['خلاصه و سؤال‌ها', 'بررسی رخدادها', 'آزمون‌های آماری', 'کیفیت داده', 'نمودارها'])
st.sidebar.caption('خلاصه‌ها کل داده پاک‌شده را پوشش می‌دن. صفحه بررسی رخدادها از جدول جزئیات SQL با بزرگی حداقل ۴٫۵ استفاده می‌کنه.')

if page == 'خلاصه و سؤال‌ها':
    columns = st.columns(4)
    columns[0].metric('زلزله‌های پاک‌شده', f"{overview['clean_rows']:,}")
    columns[1].metric('میانگین بزرگی', f"{overview['mean_magnitude']:.2f}")
    columns[2].metric('بیشترین بزرگی', f"{overview['max_magnitude']:.2f}")
    columns[3].metric('کشور نامشخص / دریایی', f"{overview['unresolved_country_percent']:.1f}%")
    st.markdown(f"بازه واقعی فایل: <bdi dir='ltr'>{overview['date_min'][:10]}</bdi> تا <bdi dir='ltr'>{overview['date_max'][:10]}</bdi> (UTC)", unsafe_allow_html=True)
    country_data = load_table('countries').head(12).sort_values('count')
    st.plotly_chart(px.bar(country_data, x='count', y='country', orientation='h',
        title='Most recorded events — all magnitudes', labels={'count':'Recorded events','country':'Country / territory label'}), width='stretch')
    st.caption('این رتبه‌بندی خطر واقعی کشورها نیست؛ پوشش شبکه ثبت و مکان‌های نامشخص روی آن اثر دارند.')
    answers = load_table('question_answers')
    for row in answers.itertuples():
        with st.expander(row.id + ' — ' + row.question):
            st.write(row.answer)
            st.image(str(ROOT / 'reports/figures' / row.figure))
    st.download_button('دریافت جدول جواب سؤال‌ها', answers.to_csv(index=False).encode('utf-8-sig'), 'question_answers.csv', 'text/csv')

elif page == 'بررسی رخدادها':
    st.subheader('فیلتر رخدادهای دیتابیس')
    st.caption('جزئیات SQL: بزرگی حداقل ۴٫۵؛ فیلترهای این صفحه فقط روی همین صفحه اثر دارند.')
    countries = load_table('countries')['country'].tolist()
    country = st.sidebar.selectbox('کشور یا قلمرو', ['همه'] + sorted(countries))
    years = load_table('yearly')['year']
    year_range = st.sidebar.slider('بازه سال', int(years.min()), int(years.max()), (int(years.min()), int(years.max())))
    magnitude = st.sidebar.slider('حداقل بزرگی', 4.5, 9.5, 4.5, .1)
    db = ROOT / 'data/earthquakes.sqlite'
    if not db.exists():
        st.error('دیتابیس وجود نداره؛ نوت‌بوک را اجرا کن.'); st.stop()
    try:
        filtered = filtered_events(country, *year_range, magnitude, db.stat().st_mtime)
    except sqlite3.DatabaseError:
        st.error('دیتابیس آماده نیست؛ تحلیل را کامل اجرا کن.')
        st.stop()
    if filtered.empty:
        st.info('با این فیلترها رخدادی پیدا نشد. کشور، سال یا حداقل بزرگی را تغییر بده.')
        st.stop()
    metrics = st.columns(3)
    metrics[0].metric('تعداد مطابق فیلتر', f'{len(filtered):,}')
    metrics[1].metric('میانگین بزرگی', f"{filtered['magnitude'].mean():.2f}")
    metrics[2].metric('میانه عمق (km)', f"{filtered['depth'].median():.2f}")
    annual = filtered.groupby('year').size().reset_index(name='count')
    st.plotly_chart(px.line(annual, x='year', y='count', markers=True, title='Filtered recorded events by year'), width='stretch')
    points = filtered.sample(min(15000, len(filtered)), random_state=42)
    st.caption(f'نقشه و پراکندگی: {len(points):,} نقطه با نمونه‌گیری ثابت؛ نمودار سالانه از کل نتیجه فیلتر است.')
    st.plotly_chart(interactive_map(points, 'Filtered locations — fixed sample', 'nearby_place'), width='stretch')
    st.plotly_chart(px.scatter(points, x='depth', y='magnitude', color='country', opacity=.35,
        title='Depth vs magnitude', labels={'depth':'Depth (km)'}), width='stretch')
    st.dataframe(filtered.sort_values('magnitude', ascending=False).head(500), width='stretch')
    st.caption('جدول نمایشی حداکثر ۵۰۰ ردیف دارد. فایل دانلودی تمام نتیجه فیلتر را دارد.')
    st.download_button('دریافت نتیجه کامل فیلتر', filtered.to_csv(index=False).encode('utf-8-sig'), 'filtered_events.csv', 'text/csv')

elif page == 'آزمون‌های آماری':
    st.subheader('آزمون‌ها و شرایط تفسیر')
    st.write('این نتایج از اجرای نوت‌بوک هستند؛ نمونه‌ها و فرضیه‌ها ثابت‌اند. استقلال رخدادها به خاطر پس‌لرزه‌ها محدود است و نتیجه‌ها اکتشافی‌اند.')
    st.dataframe(load_table('statistical_tests'), width='stretch')
    st.dataframe(load_table('test_coverage'), width='stretch')
    st.image(str(ROOT / 'reports/figures/25_paired_tests.png'))
    st.caption('زوج‌ها بر اساس سال مشترک ساخته شدند. دو گروه مشاهده‌ای، آزمایش A/B تصادفی نیستند.')

elif page == 'کیفیت داده':
    st.subheader('چه چیزی تغییر کرد و چرا؟')
    st.dataframe(load_table('cleaning_log'), width='stretch')
    st.dataframe(load_table('quality_before'), width='stretch')
    st.dataframe(load_table('outlier_review'), width='stretch')
    st.write('پرت‌های آماری خودکار حذف نشدن. مقدارهای مکانی نامشخص هم با کشور ساختگی پر نشدن.')
    st.dataframe(load_table('unresolved_regions').head(30), width='stretch')
    st.dataframe(load_table('final_information'), width='stretch')

else:
    st.subheader('نمودارهای ذخیره‌شده')
    figures = sorted((ROOT / 'reports/figures').glob('*.png'))
    selected = st.selectbox('انتخاب نمودار', [p.name for p in figures])
    st.image(str(ROOT / 'reports/figures' / selected), width='stretch')
    st.caption('روش ساخت و تفسیر هر نمودار در نوت‌بوک آمده. فایل‌های تعاملی هم در reports/interactive هستند.')
