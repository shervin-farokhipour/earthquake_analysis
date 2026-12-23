"""API خواندنی پروژه. اجرا: uvicorn api:app --host 127.0.0.1 --port 8000"""
from datetime import date
from pathlib import Path
import sqlite3
from fastapi import FastAPI, HTTPException, Query

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / 'data/earthquakes.sqlite'
app = FastAPI(title='Earthquake Analysis API', version='1.0',
              description='Summary tables cover all cleaned earthquakes. Event details cover magnitude >= 4.5. Country labels are inferred from catalogue text.')


def read_query(sql, params=()):
    if not DB_PATH.exists():
        raise HTTPException(503, 'Database is missing. Run python run_analysis.py first.')
    connection = sqlite3.connect(f'{DB_PATH.as_uri()}?mode=ro', uri=True)
    connection.row_factory = sqlite3.Row
    try:
        return [dict(row) for row in connection.execute(sql, params).fetchall()]
    except sqlite3.OperationalError:
        raise HTTPException(503, 'Database is not ready. Complete the analysis first.')
    finally:
        connection.close()


@app.get('/health')
def health():
    read_query('SELECT count(*) FROM country_totals')
    return {'status': 'ready', 'event_details_min_magnitude': 4.5}


@app.get('/summary')
def summary():
    result = read_query('SELECT SUM(count) AS clean_rows FROM country_totals')[0]
    result['sql_event_rows'] = read_query('SELECT COUNT(*) AS n FROM events')[0]['n']
    result['event_details_scope'] = 'magnitude >= 4.5, all available years'
    result['summary_scope'] = 'all cleaned earthquake records'
    return result


@app.get('/countries')
def countries(limit: int = Query(20, ge=1, le=300)):
    return read_query('SELECT * FROM country_totals ORDER BY count DESC LIMIT ?', (limit,))


@app.get('/years')
def years():
    return read_query('SELECT * FROM yearly_totals ORDER BY year')


@app.get('/events')
def events(country: str | None = None, min_magnitude: float = Query(4.5, ge=4.5, le=10),
           start_date: date | None = None, end_date: date | None = None,
           limit: int = Query(100, ge=1, le=500), offset: int = Query(0, ge=0)):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(422, 'start_date must be on or before end_date')
    sql = '''SELECT e.event_id,e.date,e.magnitude,e.depth,e.latitude,e.longitude,
             e.nearby_place,l.region,c.country FROM events e
             JOIN locations l ON e.location_id=l.location_id
             JOIN countries c ON l.country_id=c.country_id WHERE e.magnitude >= ?'''
    params = [min_magnitude]
    if country:
        sql += ' AND c.country = ?'
        params.append(country)
    if start_date:
        sql += ' AND substr(e.date,1,10) >= ?'
        params.append(str(start_date))
    if end_date:
        sql += ' AND substr(e.date,1,10) <= ?'
        params.append(str(end_date))
    sql += ' ORDER BY e.magnitude DESC,e.event_id LIMIT ? OFFSET ?'
    params.extend([limit, offset])
    return {'scope': 'magnitude >= 4.5', 'limit': limit, 'offset': offset,
            'events': read_query(sql, params)}
