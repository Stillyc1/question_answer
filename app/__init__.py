"""
Инициализация пакета `app`.
Автоматически импортирует все модели из `app.core.models`,
чтобы Alembic и SQLAlchemy могли их обнаружить.
"""

from importlib import import_module
from pathlib import Path

# Путь к папке с моделями
models_dir = Path(__file__).parent / "core" / "models"

# Автоматический импорт всех моделей (кроме __init__.py и base_schema.py)
for file in models_dir.glob("*.py"):
    if file.name not in ("__init__.py", "base_schema.py") and not file.name.startswith("_"):
        module_name = f"app.core.models.{file.stem}"
        import_module(module_name)
