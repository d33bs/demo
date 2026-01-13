def do_thing(items=[]):
    try:
        items.append(1)
        return sum(items) / 0
    except Exception:
        pass
