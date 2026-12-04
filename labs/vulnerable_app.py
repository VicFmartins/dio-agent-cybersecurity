"""Antipadrão intencional, exclusivo do laboratório SQLite em memória."""


def login(db, username, password):
    # Intencionalmente vulnerável para comparar com a consulta parametrizada.
    query = "SELECT salt, digest FROM users WHERE username = '" + username + "'"
    row = db.execute(query).fetchone()
    from labs.app import password_hash
    import hmac

    return bool(row and hmac.compare_digest(password_hash(password, row[0]), row[1]))
