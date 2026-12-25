import signal
import sys

from . import config, logs, server


def stop(signum, frame):
    logs.write("INFO", "stopped")
    sys.exit()


signal.signal(signal.SIGTERM, stop)
signal.signal(signal.SIGINT, stop)

app = server.create()
logs.write("INFO", "listening", port=config.PORT, owner=config.OWNER)
app.serve_forever()
