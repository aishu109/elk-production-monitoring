# Simulated incident runbook
1. Confirm time range, ingest freshness, and error scope in Kibana. Check `_cluster/health` and `_cat/indices` if data is absent.
2. Filter payment API 5xx responses, compare p95 latency and other services. The generator deliberately injects timeouts; real root cause would require upstream metrics/traces.
3. Check `docker compose logs logstash` for parsing or indexing issues. Verify source delivery; do not delete an index to resolve missing logs.
4. Stop incident generation, send healthy traffic, isolate the new time range and verify recovery. The rolling 15-minute alert may remain active until old errors age out.
5. Document symptoms, evidence, actions and remaining uncertainty. No real remediation, SLO or paging integration is implied.

Interview topics: index templates, mapping conflicts, keyword versus text, KQL vs DSL, shard/replica health, Logstash filters, alert thresholds, p95 vs average, ILM and migration strategy. This lab does not implement ILM, TLS, distributed HA, Filebeat, Watcher or real banking monitoring.
