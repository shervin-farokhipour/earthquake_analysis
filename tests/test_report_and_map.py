from pathlib import Path
import pandas as pd
from src.maps import interactive_map
from src.report import create_report, readable
import src.report as report_module


def test_offline_map_preserves_coordinates():
    points = pd.DataFrame({'longitude': [10, 50], 'latitude': [20, -30],
                           'magnitude': [4.5, 6], 'place': ['A', 'B']})
    figure = interactive_map(points, 'Test map')
    assert list(figure.data[0].x) == [10, 50]
    assert list(figure.data[0].y) == [20, -30]
    assert len(figure.data[1].x) > 100
    assert figure.data[1].connectgaps is False
    assert all(trace.type in ['scatter', 'scattergl'] for trace in figure.data)


def test_report_uses_current_answers_and_escapes_text(tmp_path, monkeypatch):
    monkeypatch.setattr(report_module, 'project_root', lambda: tmp_path)
    folder = tmp_path / 'reports'
    (folder / 'tables').mkdir(parents=True)
    (folder / 'figures').mkdir()
    pd.DataFrame([{'test':'Welch', 'statistic':2.0, 'p_value':.04,
                   'p_bonferroni':.36, 'decision_adjusted':'Not rejected'}]).to_csv(folder/'tables/statistical_tests.csv', index=False)
    answers = pd.DataFrame([{'id':'Q01','question':'Test question','answer':'Old answer',
                             'table':'result.csv','figure':'result.png'}])
    info = {'raw_rows':10,'raw_columns':12,'clean_rows':8,'clean_columns':24,
            'date_min':'1990-01-01','date_max':'2023-07-29'}
    create_report(answers, info)
    answers.loc[0, 'answer'] = 'New answer <script>alert(1)</script>'
    create_report(answers, info)
    text = (folder/'report.html').read_text(encoding='utf-8')
    assert 'Old answer' not in text
    assert 'New answer &lt;script&gt;' in text
    assert '<script>alert(1)</script>' not in text
    assert 'tables/result.csv' in text


def test_report_date_keeps_full_time_in_title():
    assert 'title="2023-07-29 11:08:57.884000+00:00"' in readable('2023-07-29 11:08:57.884000+00:00')
