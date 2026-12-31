# Ex04 - Buscar tarefas de um usuario
def list_open_tasks(user_id: int) -> tuple[str, tuple[int]]:
    sql = """
    SELECT id, user_id, title, done
    FROM tasks
    WHERE user_id = %s AND done = FALSE
    ORDER BY id ASC;
    """
    params = (user_id,)
    return sql, params
