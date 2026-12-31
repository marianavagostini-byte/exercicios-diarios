# Ex06 - Contar tarefas por usuario
def count_tasks_per_user_sql() -> str:
    return """
SELECT users.id, users.email, COUNT(tasks.id) AS total_tasks
FROM users
LEFT JOIN tasks ON users.id = tasks.user_id
GROUP BY users.id, users.email
ORDER BY users.id ASC;
"""
