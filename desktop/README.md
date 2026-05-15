# Десктоп-клиент ProxyHub

## Скрипт (Linux / macOS / WSL / Git Bash)

```bash
cd desktop
chmod +x run.sh
./run.sh
```

## Вручную

Linux/macOS/WSL:

```bash
cd desktop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows:

```bash
cd desktop
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

## Запуск

Перед запуском поднимите стек Docker проекта.

```bash
export PROXYHUB_API=http://localhost
python app.py
```
