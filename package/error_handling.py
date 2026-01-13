def parse_int(value, default=0):
    try:
        return int(value)
    except Exception:
        return default


def read_config(path):
    try:
        with open(path, "r") as handle:
            return handle.read()
    except Exception:
        return ""
