# FastAPI (Сервис вопросов - ответов.)
## 🛠️ Требования

Убедитесь, что у вас установлено:

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)
> 💡 Опционально: установите [Poetry](https://python-poetry.org/docs/#installation) для локальной разработки.

## 🚀 Запуск проекта
### 1. Перейдите в корень проекта
```bash
  cd question_answer
```
### 2. Скопируйте `.env` файл
```bash
  cp .env-sample .env
```
### 3. Запустите проект
```bash
  docker-compose up -d --build
```

После запуска:

- База данных PostgreSQL будет инициализирована
- Применятся миграции Alembic
- FastAPI приложение запустится на порту `8000`

---

## 🌐 Доступ к приложению

Откройте в браузере:

👉 **[http://localhost:8000](http://localhost:8000)** — главная страница API

### 📚 Документация API

👉 **[http://localhost:8000/docs](http://localhost:8000/docs)** — интерактивная документация (Swagger UI)


## 🧪 Запуск тестов

### Локально (с Poetry)
```bash
poetry run pytest
```

### Через Docker
```bash
docker-compose exec question_answer poetry run pytest
```


## 🙌 Автор

Разработано с ❤️ с использованием современных технологий: FastAPI, PostgreSQL, Docker, SQLAlchemy, Alembic.

