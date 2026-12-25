import json
from datetime import datetime


def level_for(status):
    if status >= 500:
        return "ERROR"
    if status >= 400:
        return "WARNING"
    return "INFO"


def write(level, msg, **details):
    line = {"time": datetime.now().isoformat(), "level": level, "msg": msg}
    line.update(details)
    print(json.dumps(line, ensure_ascii=False), flush=True)
