# Ex02 - Inserir usuario com parametro
def insert_user(email: str) -> tuple[str, tuple[str]]:
    sql = """
    INSERT INTO users (email)
    VALUES (%s)
    RETURNING id;
    """
    params = (email,)
    return sql, params
