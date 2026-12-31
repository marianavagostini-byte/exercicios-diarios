# Ex07 - Indice para busca frequente
def create_tasks_index_sql() -> str:
    return """
CREATE INDEX idx_tasks_user_done ON tasks (user_id, done);
"""
