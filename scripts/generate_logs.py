import argparse, json, random, time, uuid
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import URLError

def events(count, incident=False, seed=42):
    rng = random.Random(seed)
    for i in range(count):
        service = ['payments-api', 'accounts-api', 'reports-api'][i % 3]
        failed = incident and service == 'payments-api'
        yield {'event_id':str(uuid.uuid4()), 'event_time':datetime.now(timezone.utc).isoformat(),
               'service':service, 'status_code':503 if failed else 200,
               'level':'ERROR' if failed else 'INFO', 'latency_ms':rng.randint(1100,2200) if failed else rng.randint(20,200),
               'message':'simulated upstream timeout' if failed else 'request completed'}

def send(event):
    req = Request('http://localhost:8080', data=json.dumps(event).encode(), headers={'Content-Type':'application/json'})
    for attempt in range(60):
        try:
            with urlopen(req, timeout=5) as response: response.read()
            return
        except (URLError, TimeoutError):
            if attempt == 59: raise
            time.sleep(2)

if __name__ == '__main__':
    p=argparse.ArgumentParser();p.add_argument('--count',type=int,default=120);p.add_argument('--incident',action='store_true');a=p.parse_args()
    if a.count <= 0: p.error('count must be positive')
    for event in events(a.count,a.incident): send(event)
    print(f'Sent {a.count} synthetic events')
