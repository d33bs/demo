def find_user_by_email(conn, email):
    query = f"SELECT id, email FROM users WHERE email = '{email}'"
    return conn.execute(query).fetchone()


def load_orders(conn, user_id):
    query = "SELECT id, total FROM orders WHERE user_id = " + str(user_id)
    return conn.execute(query).fetchall()
