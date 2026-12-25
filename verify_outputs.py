"""بررسی سازگاری خروجی واقعی، مستقل از تست API با داده کوچک."""
from pathlib import Path
import json
import sqlite3
import pandas as pd
import nbformat
from src.report import readable

ROOT = Path(__file__).resolve().parent
overview = json.loads((ROOT / 'reports/overview.json').read_text(encoding='utf-8'))
tables = ROOT / 'reports/tables'
checks = []


def check(name, condition):
    checks.append({'check': name, 'passed': bool(condition)})
    assert condition, name


log = pd.read_csv(tables / 'cleaning_log.csv')
check('Cleaning counts reconcile', int(log['removed'].sum()) == overview['raw_rows'] - overview['clean_rows'])
check('Cleaning stages connect', (log['after'].iloc[:-1].to_numpy() == log['before'].iloc[1:].to_numpy()).all())
yearly = pd.read_csv(tables / 'yearly.csv')
check('Annual counts cover full clean dataset', int(yearly['count'].sum()) == overview['clean_rows'])
countries = pd.read_csv(tables / 'countries.csv')
unknown = pd.read_csv(tables / 'unresolved_regions.csv')
check('Country counts include accounted unknowns', int(countries['count'].sum()+unknown['count'].sum()) == overview['clean_rows'])
mapping = pd.read_csv(tables / 'country_mapping.csv').set_index('region')
check('Puerto Rico is kept as a separate territory label', mapping.loc['Puerto Rico','country'] == 'Puerto Rico')
check('Ambiguous Georgia is not silently assigned', mapping.loc['Georgia','country'] == 'Unknown / offshore')
answers = pd.read_csv(tables / 'question_answers.csv')
check('12 answered questions', len(answers) == 12 and answers['answer'].notna().all())
for row in answers.itertuples():
    check('Evidence files for ' + row.id, (tables / row.table).exists() and (ROOT / 'reports/figures' / row.figure).exists())
tests = pd.read_csv(tables / 'statistical_tests.csv')
check('All calculated p-values finite and within [0,1]', tests['p_value'].notna().all() and tests['p_value'].between(0,1).all())
main = tests[tests['family'].eq('main')]
check('Bonferroni values reconcile', ((main['p_value']*len(main)).clip(upper=1)-main['p_bonferroni']).abs().max() < 1e-12)
paired = pd.read_csv(tables / 'paired_years.csv')
check('Real paired years unique and complete', paired['year'].is_unique and paired[['Japan','Chile']].notna().all().all())
with sqlite3.connect(ROOT / 'data/earthquakes.sqlite') as connection:
    check('Foreign keys valid', connection.execute('PRAGMA foreign_key_check').fetchall() == [])
    n = connection.execute('SELECT COUNT(*) FROM events').fetchone()[0]
    check('SQL event count matches declared scope', n == overview['sql_rows'])
    check('SQL scope threshold respected', connection.execute('SELECT MIN(magnitude) FROM events').fetchone()[0] >= 4.5)
    check('SQL summary covers full data', connection.execute('SELECT SUM(count) FROM country_totals').fetchone()[0] == overview['clean_rows'])
    joined = connection.execute('SELECT COUNT(*) FROM events e JOIN locations l ON e.location_id=l.location_id JOIN countries c ON l.country_id=c.country_id').fetchone()[0]
    check('SQL joins preserve event rows', joined == n)
    check('SQLite integrity', connection.execute('PRAGMA integrity_check').fetchone()[0] == 'ok')
import pyarrow.parquet as pq
check('Processed data contains all clean rows', pq.ParquetFile(ROOT/'data/processed/earthquakes.parquet').metadata.num_rows == overview['clean_rows'])
check('31 saved analytical figures', len(list((ROOT/'reports/figures').glob('*.png'))) == 31)
check('3 interactive figures', len(list((ROOT/'reports/interactive').glob('*.html'))) == 3)
nb = nbformat.read(ROOT/'notebooks/earthquake_analysis.ipynb', as_version=4)
code_cells = [cell for cell in nb.cells if cell.cell_type == 'code']
check('Notebook fully executed in order', [cell.execution_count for cell in code_cells] == list(range(1, len(code_cells)+1)))
check('Notebook has no error output', not any(output.output_type == 'error' for cell in code_cells for output in cell.outputs))
inline_figures = [output.data['application/vnd.plotly.v1+json']
                  for cell in code_cells for output in cell.outputs
                  if 'application/vnd.plotly.v1+json' in output.get('data', {})]
check('Three interactive charts saved inside the notebook',
      len(inline_figures) == 3 and all(figure.get('data') and figure.get('layout') for figure in inline_figures))
metadata = pq.ParquetFile(ROOT/'data/processed/earthquakes.parquet')
check('Processed column count matches overview', len(metadata.schema_arrow.names) == overview['clean_columns'])
check('Original columns match data dictionary', len(pd.read_csv(tables/'data_dictionary.csv')) == overview['raw_columns'])
script = (ROOT/'run_analysis.py').read_text(encoding='utf-8')
check('Python script contains all notebook code cells', all(cell.source.strip() in script for cell in code_cells))
report = (ROOT/'reports/report.html').read_text(encoding='utf-8')
check('HTML report contains current answers', all(readable(answer) in report for answer in answers['answer']))
comparison = pd.read_csv(tables/'country_comparison.csv').set_index('country')
answer8 = answers.set_index('id').loc['Q08']
check('Q08 numeric evidence points to full group means', answer8['table'] == 'country_comparison.csv' and all(f'{comparison.loc[country,"mean_magnitude"]:.3f}' in answer8['answer'] for country in ['Japan','Chile','Indonesia']))
descriptive = pd.read_csv(tables/'descriptive_statistics.csv').set_index('variable')
check('CV is not presented for magnitude or geographic coordinates', descriptive.loc[['magnitude','latitude','longitude'],'cv_percent'].isna().all())
coast = pd.read_csv(ROOT/'data/maps/coastlines.csv').dropna()
check('Local coastline coordinates are valid', len(coast)>100 and coast['longitude'].between(-180,180).all() and coast['latitude'].between(-90,90).all())
project_scripts = list(ROOT.glob('*.py')) + list((ROOT/'src').glob('*.py')) + list((ROOT/'tests').glob('*.py'))
source_text = '\n'.join(path.read_text(encoding='utf-8') for path in project_scripts) + '\n'.join(cell.source for cell in nb.cells)
personal_prefixes = ['C:' + separator + 'Users' + separator for separator in ['/', chr(92)]]
check('Code has no personal Windows user directory', not any(prefix in source_text for prefix in personal_prefixes))
result = {'all_passed': True, 'checks': checks,
          'scope': 'Local Python verification. Colab cloud execution not performed.',
          'notebook_code_cells': len(code_cells)}
(ROOT/'reports/validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Passed {len(checks)} output checks.')
