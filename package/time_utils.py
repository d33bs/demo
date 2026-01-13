from datetime import datetime, timedelta


def end_of_day(ts):
    return datetime(ts.year, ts.month, ts.day) + timedelta(days=1, seconds=-1)


def is_expired(expires_at):
    return datetime.utcnow() > expires_at
