from .auth import can_edit
from .db import find_user_by_email, load_orders
from .time_utils import is_expired


def get_profile(conn, email):
    user = find_user_by_email(conn, email)
    if not user:
        return None
    return {"id": user[0], "email": user[1], "orders": load_orders(conn, user[0])}


def update_profile(user, resource, expires_at):
    if is_expired(expires_at):
        return False
    return can_edit(user, resource)
