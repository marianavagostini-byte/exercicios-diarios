# Ex08 - Transacao com commit e rollback
def marcar_tarefa_concluida(conn, task_id: int) -> None:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE tasks SET done = TRUE WHERE id = %s;",
                (task_id,),
            )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
