# ProxyHub

Сервис прокси-доступа: регистрация на сайте, ключ на почту, десктоп-клиент подключается к свободной VM.

**Стек:** FastAPI + SQLAlchemy + Celery + PostgreSQL + Redis · Vue 3 + Vuetify · Tkinter.

## Что внутри

| Сервис | Зачем |
|--------|--------|
| **backend** | API, JWT, WebSocket статуса |
| **postgres** | Пользователи и виртуалки |
| **redis** | Очередь Celery |
| **celery-worker** | Письма с ключом |
| **frontend** | SPA + nginx, проксирует `/api` и `/ws` |
| **adminer** | Смотреть БД |
| **desktop** | Tkinter на хост-машине |

Структура backend: роутеры - сервисы - репозитории.

## Запуск

Нужны Docker и Docker Compose.

```bash
git clone https://github.com/AivanSpooky/ProxyHub.git
cd ProxyHub
docker compose up -d --build
```

Открыть:

| Что | URL |
|-----|-----|
| Сайт | http://localhost |
| Swagger | http://localhost:8000/docs (или http://localhost/docs через nginx) |
| Adminer | http://localhost:8080 - PostgreSQL, сервер `postgres`, логин/пароль/БД: `proxyhub` |

Проверка:

```bash
docker compose ps
curl http://localhost:8000/api/health
```

Должно быть `{"status":"ok"}`, контейнеры в статусе **running**.

Переменные - в `.env`. Порт Adminer: `ADMINER_PORT`.

Сброс БД с нуля: `docker compose down -v` и снова `up -d --build`.

## Как пользоваться

1. **Регистрация** - http://localhost/register  
2. **Ключ** - по умолчанию `MAIL_BACKEND=console`, письмо в логах:

   ```bash
   docker compose logs -f celery-worker
   ```

   Реальная почта: в `.env` поставить `MAIL_BACKEND=smtp` и заполнить `SMTP_*` (например Mailtrap).

3. **Личный кабинет** - http://localhost/login - http://localhost/profile (ключ, смена пароля, новый ключ).

4. **Десктоп** - из каталога `desktop`:

   ```bash
   chmod +x run.sh
   ./run.sh
   ```

   Ключ - «Подключиться» - `POST /api/activate-key` - WebSocket `/ws/connection-status/{user_id}`.

Подробнее только про десктоп: [`desktop/README.md`](desktop/README.md).

## Пример работы

![register](imgs/register.png)

![key-log](imgs/key-log.png)

![profile](imgs/profile.png)

![client](imgs/client.png)

## API

- `POST /api/auth/register` - регистрация, ключ уходит в Celery на почту  
- `POST /api/auth/login` - JWT  
- `GET /api/users/me`, `POST /api/users/me/rotate-key`, `POST /api/users/me/change-password`  
- `POST /api/activate-key` - десктоп, выдача свободной VM, ключ одноразовый (`activation_key` обнуляется)  
- `WS /ws/connection-status/{user_id}` - статус; при закрытии сокета VM освобождается  

Полная схема - в Swagger.

## Разработка

**Всё в Docker** - основной сценарий, см. выше.

**Фронт отдельно**:

```bash
cd frontend
npm install
npm run dev
```

Vite проксирует `/api` и `/ws` на `localhost:8000`. Нужен запущенный backend (`docker compose up -d backend postgres redis` или весь стек).

**Тесты backend** - из корня репозитория, стек уже поднят:

```powershell
docker compose run --rm --entrypoint sh backend -c "alembic upgrade head && pytest tests/"
```

## Структура репозитория

```
ProxyHub/
  backend/
  frontend/
  desktop/
  imgs/              # скриншоты для README (Git LFS)
  docker-compose.yml
  .env.example
```
