import json, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError

def setup():
    body = (Path(__file__).resolve().parents[1] / 'elasticsearch/index-template.json').read_bytes()
    for attempt in range(60):
        try:
            req = Request('http://localhost:9200/_index_template/api-logs', data=body, headers={'Content-Type':'application/json'}, method='PUT')
            with urlopen(req, timeout=5) as response:
                print(response.read().decode())
            return
        except (URLError, TimeoutError):
            if attempt == 59: raise
            time.sleep(3)
if __name__ == '__main__': setup()
