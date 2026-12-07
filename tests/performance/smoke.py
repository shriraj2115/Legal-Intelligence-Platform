"""Measure successful loopback liveness responses for a small synthetic workload."""

import json
from concurrent.futures import ThreadPoolExecutor
from math import ceil
from time import perf_counter
from urllib.error import URLError
from urllib.request import urlopen

REQUESTS = 200
WORKERS = 8


def probe(_: int) -> float | None:
    started = perf_counter()
    try:
        with urlopen("http://127.0.0.1:8000/health/live", timeout=3) as response:
            if json.load(response) == {"status": "alive"}:
                return (perf_counter() - started) * 1000
    except (URLError, TimeoutError, ValueError):
        pass
    return None


def main():
    started = perf_counter()
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        timings = sorted(time for time in pool.map(probe, range(REQUESTS)) if time is not None)
    elapsed = perf_counter() - started
    errors = REQUESTS - len(timings)
    percentiles = {
        f"p{p}_ms": round(timings[ceil(len(timings) * p / 100) - 1], 2)
        for p in (50, 95, 99)
        if timings
    }
    print(
        json.dumps(
            {
                "requests": REQUESTS,
                "workers": WORKERS,
                "errors": errors,
                "successful_requests_per_second": round(len(timings) / elapsed, 2),
                **percentiles,
            }
        )
    )
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
