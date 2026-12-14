import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

def evaluate(total, errors, p95):
    if not total: return {'status':'NO_DATA','exit_code':3,'requests':0}
    rate=errors/total*100
    triggered=rate >= 10 or (p95 is not None and p95 >= 1000)
    return {'status':'ALERT' if triggered else 'OK','exit_code':2 if triggered else 0,'requests':total,'error_rate_pct':round(rate,2),'p95_ms':p95}

def main():
    query={'size':0,'track_total_hits':True,'query':{'range':{'@timestamp':{'gte':'now-15m'}}},'aggs':{'errors':{'filter':{'range':{'status_code':{'gte':500}}}},'latency':{'percentiles':{'field':'latency_ms','percents':[95]}}}}
    req=Request('http://localhost:9200/api-logs-*/_search?allow_no_indices=true&ignore_unavailable=true',data=json.dumps(query).encode(),headers={'Content-Type':'application/json'})
    with urlopen(req,timeout=10) as response: result=json.load(response)
    agg=result['aggregations']; outcome=evaluate(result['hits']['total']['value'],agg['errors']['doc_count'],agg['latency']['values']['95.0'])
    print(json.dumps(outcome));return outcome['exit_code']
if __name__=='__main__': raise SystemExit(main())
