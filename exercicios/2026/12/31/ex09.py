# Ex09 - UPSERT por email
def upsert_user(email: str) -> tuple[str, tuple[str]]:
    sql = """
    INSERT INTO users (email)
    VALUES (%s)
    ON CONFLICT (email)
    DO UPDATE SET email = EXCLUDED.email
    RETURNING id;
    """
    params = (email,)
    return sql, params
