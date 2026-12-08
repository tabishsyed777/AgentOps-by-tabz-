import json
import sys


def log(event: str, message: str) -> None:
    print(json.dumps({"event": event, "message": message}), file=sys.stderr)
