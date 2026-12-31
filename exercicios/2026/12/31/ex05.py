# Ex05 - JOIN users e tasks
def join_users_tasks_sql() -> str:
    return """
SELECT users.email, tasks.title
FROM tasks
INNER JOIN users ON users.id = tasks.user_id;
"""
