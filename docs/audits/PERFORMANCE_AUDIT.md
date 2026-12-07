# Performance

Ran the documented Python alternative at tests/performance/smoke.py against native loopback FastAPI. One process, 8 client threads and 200 successful liveness requests. No TLS, PostgreSQL operations, gateway or authenticated tenant mix was part of this probe.

| Measure | Result |
|---|---|
| Client errors | 0 of 200 |
| Successful responses per second | 148.33 |
| Latency p50 / p95 / p99 | 28.40 / 46.69 / 663.86 ms |
| API process CPU time before / after | 1.09 / 1.88 s |
| API process working set before / after | 73,031,680 / 81,752,064 bytes |

The run establishes a single native liveness baseline. Cold-start scheduling and concurrent activity were uncontrolled. Database throughput, authenticated workloads, rate-limit behavior, noisy neighbors, retry recovery and capacity limits require separate testing.
