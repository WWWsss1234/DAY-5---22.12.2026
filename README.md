# Движок для текстового квеста

Модульное приложение на Python, реализующее Data-Driven Design:
сценарий хранится в JSON, логика игры отделена от интерфейса и хранения.

## Структура
- `core/` — модели данных (`Scene`, `Choice`, `Scenario`, `PlayerState`)
- `modules/` — `loader` (загрузка и валидация), `engine` (ядро), `save_manager`, `editor`
- `app/` — консольный интерфейс и точка входа `main.py`
- `data/` — сценарий и сохранение
- `tests/` — unit-тесты

## Запуск
```powershell
.\.venv\Scripts\Activate.ps1
$env:PYTHONPATH="."
python app/main.py