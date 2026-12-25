# Architecture

Campus Notice Board is a small web page where students post notices.

## How it works

1. The browser sends a request to the application.
2. The application saves the notices in a small database file.
3. It writes one log line for every request.
4. Prometheus reads the numbers from `/metrics`.
5. Grafana draws the graphs.

Jenkins takes the code from GitHub, tests it and builds the Docker image.

## Files of the application

| File | What it does |
| --- | --- |
| `page.html` | The page you see in the browser |
| `server.py` | Answers the requests |
| `store.py` | Saves, lists and deletes notices |
| `metrics.py` | Counts the requests for Prometheus |
| `logs.py` | Writes the log lines |
| `config.py` | Settings such as the port |
| `__main__.py` | Starts the application |
