from threading import Lock

lock = Lock()
counts = {}
times = {"sum": 0, "count": 0}


def add(route, status, seconds):
    with lock:
        key = (route, status)
        counts[key] = counts.get(key, 0) + 1
        times["sum"] += seconds
        times["count"] += 1


def as_text():
    lines = []
    with lock:
        for (route, status), number in counts.items():
            lines.append(f'http_requests_total{{route="{route}",status="{status}"}} {number}')
        lines.append(f'http_request_duration_seconds_sum {times["sum"]}')
        lines.append(f'http_request_duration_seconds_count {times["count"]}')
    return "\n".join(lines) + "\n"
