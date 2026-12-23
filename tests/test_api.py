import sqlite3
import pytest
from fastapi.testclient import TestClient
import api


@pytest.fixture
def client(tmp_path, monkeypatch):
    db = tmp_path / 'test.sqlite'
    connection = sqlite3.connect(db)
    connection.executescript('''
    CREATE TABLE countries(country_id INTEGER PRIMARY KEY,country TEXT);
    CREATE TABLE locations(location_id INTEGER PRIMARY KEY,country_id INTEGER,region TEXT);
    CREATE TABLE events(event_id INTEGER PRIMARY KEY,location_id INTEGER,date TEXT,year INTEGER,
      magnitude REAL,depth REAL,latitude REAL,longitude REAL,nearby_place TEXT);
    CREATE TABLE country_totals(country TEXT,count INTEGER,mean_magnitude REAL,strong_count INTEGER);
    CREATE TABLE yearly_totals(year INTEGER,count INTEGER);
    INSERT INTO countries VALUES(1,'Japan'),(2,'Chile');
    INSERT INTO locations VALUES(1,1,'Japan'),(2,2,'Chile');
    INSERT INTO events VALUES(1,1,'2020-01-01 10:00:00+00:00',2020,5.1,10,35,140,'A');
    INSERT INTO events VALUES(2,2,'2021-01-02 12:00:00+00:00',2021,6.2,20,-30,-70,'B');
    INSERT INTO country_totals VALUES('Japan',10,3.2,0),('Chile',5,4.0,1);
    INSERT INTO yearly_totals VALUES(2020,10),(2021,5);
    ''')
    connection.close()
    monkeypatch.setattr(api, 'DB_PATH', db)
    return TestClient(api.app)


def test_summary_distinguishes_full_and_sql_scope(client):
    result = client.get('/summary').json()
    assert result['clean_rows'] == 15
    assert result['sql_event_rows'] == 2


def test_country_and_magnitude_filters(client):
    result = client.get('/events', params={'country':'Chile','min_magnitude':6}).json()['events']
    assert len(result) == 1 and result[0]['event_id'] == 2


def test_end_date_includes_entire_day(client):
    result = client.get('/events', params={'start_date':'2021-01-02','end_date':'2021-01-02'}).json()['events']
    assert len(result) == 1


def test_sql_injection_is_a_literal_country(client):
    assert client.get('/events',params={'country':"Japan' OR 1=1 --"}).json()['events'] == []


@pytest.mark.parametrize('params',[{'limit':501},{'offset':-1},{'min_magnitude':4},
    {'start_date':'2022-01-01','end_date':'2020-01-01'},{'start_date':'bad-date'}])
def test_invalid_filters(client, params):
    assert client.get('/events',params=params).status_code == 422


def test_missing_database_is_explained(tmp_path, monkeypatch):
    monkeypatch.setattr(api,'DB_PATH',tmp_path/'missing.sqlite')
    assert TestClient(api.app).get('/health').status_code == 503
