# ELK production monitoring lab

A local, synthetic API monitoring lab for DataOps, SRE and ELK engineering interviews. No employer or customer data.

```mermaid
flowchart LR
    A[Python log generator] --> B[Logstash HTTP input]
    B --> C[Elasticsearch index]
    C --> D[Kibana Discover and Lens]
    C --> E[Python threshold checker]
```

## Run locally
Requires Python 3.10+ and Docker Compose v2. Allocate about 6 GB RAM to Docker if possible. The stack pins Elastic 8.19.26. Security is disabled **only for this isolated local demo**, ports bind to loopback, and no real data should be ingested. Do not deploy this configuration on a shared or public host.

```bash
 docker compose up -d elasticsearch kibana
 python3 scripts/setup_index.py
 docker compose up -d logstash
 python3 scripts/generate_logs.py --count 120 --incident
 python3 scripts/check_alert.py
```
The setup and sender retry while services initialize. Allow indexing to refresh before running the alert checker. Open http://localhost:5601, create a data view `api-logs-*` with `@timestamp`, and set the time range to Last 15 minutes. See `docs/kibana.md` for dashboard instructions and `queries/dev-tools.http` for Elasticsearch queries. No prebuilt dashboard is claimed.

## Incident scenario
Synthetic payment API errors and elevated latency. The alert checker reports the last 15 minutes' error rate and p95 latency, exits 2 when thresholds are crossed, 3 when no data exists. It is a Python polling demo, not an installed Kibana alert or Watcher.

## Testing
```bash
python3 -m unittest discover -s tests -v
```
Unit tests cover generation and alert decisions. Docker integration requires local verification. See `docs/runbook.md` for incident response and limitations.

Stop: `docker compose down`. To delete local test data only: `docker compose down -v`.

References: [Elastic Docker](https://www.elastic.co/guide/en/elasticsearch/reference/8.19/docker.html), [Logstash Docker](https://www.elastic.co/guide/en/logstash/8.19/docker-config.html).
