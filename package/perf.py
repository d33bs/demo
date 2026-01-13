def get_user_summary(conn, user_ids):
    summaries = []
    for user_id in user_ids:
        user = conn.execute("SELECT id, name FROM users WHERE id = ?", (user_id,)).fetchone()
        orders = conn.execute("SELECT id, total FROM orders WHERE user_id = ?", (user_id,)).fetchall()
        summaries.append((user, orders))
    return summaries
