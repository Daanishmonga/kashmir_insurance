"""Loads policies.csv into SQLite, runs analysis.sql, writes summary.json and dashboard.html."""
import csv, json, sqlite3
rows = list(csv.DictReader(open('policies.csv')))
db = sqlite3.connect(':memory:'); db.row_factory = sqlite3.Row
db.execute('CREATE TABLE policies (quote_id TEXT, quote_date TEXT, district TEXT, product TEXT, channel TEXT, issued INTEGER, premium_inr REAL, commission_inr REAL)')
db.executemany('INSERT INTO policies VALUES (?,?,?,?,?,?,?,?)', [list(r.values()) for r in rows])
queries = [q for q in open('analysis.sql').read().split(';') if q.strip()]
result = {n:[dict(r) for r in db.execute(q)] for n,q in zip(['monthly','districts','products','channels'], queries)}
json.dump(result, open('summary.json','w'), indent=2)
data = [[r['quote_date'][5:7], r['district'], r['product'], r['channel'], int(r['issued']), float(r['premium_inr']), float(r['commission_inr'])] for r in rows]
html = open('template.html').read().replace('__DATA__', json.dumps(data, separators=(',',':')))
open('dashboard.html','w').write(html)
