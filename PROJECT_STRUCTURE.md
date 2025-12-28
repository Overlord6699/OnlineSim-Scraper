# Структура проекта OnlineSim Scraper

```
OnlineSim_SCPAP/
│
├── 📱 Основные файлы приложения
│   ├── ui.py                    # Интерактивный UI (ГЛАВНЫЙ ФАЙЛ)
│   ├── main.py                  # CLI интерфейс
│   ├── onlinesim_api.py         # Модуль работы с API
│   └── config.py                # Конфигурация и настройки
│
├── 🚀 Запуск приложения
│   ├── start_ui.bat             # Запуск UI (Windows)
│   └── start_ui.sh              # Запуск UI (Linux/Mac)
│
├── 📚 Документация
│   ├── README.md                # Основная документация
│   ├── QUICKSTART.md            # Быстрый старт
│   ├── UI_GUIDE.md              # Руководство по UI
│   ├── FEATURES.md              # Список возможностей
│   ├── PROJECT_SUMMARY.md       # Итоги проекта
│   └── PROJECT_STRUCTURE.md     # Этот файл
│
├── 🔧 Конфигурация
│   ├── requirements.txt         # Зависимости Python
│   ├── .env                     # Переменные окружения (не в git)
│   ├── .env.example             # Пример .env файла
│   └── .gitignore               # Игнорируемые файлы
│
├── 🧪 Тестирование и отладка
│   ├── test_api.py              # Тестирование API
│   ├── debug_api.py             # Отладка signature
│   ├── debug_api2.py            # Отладка параметров
│   └── examples.sh              # Примеры использования
│
└── 📁 Системные файлы
    ├── .git/                    # Git репозиторий
    ├── .venv/                   # Виртуальное окружение
    ├── __pycache__/             # Python кэш
    └── .idea/                   # IDE настройки

```

## Описание основных файлов

### ui.py
**Главный файл интерактивного UI**
- Класс `OnlineSimUI` - основной интерфейс
- Меню с навигацией
- Выбор стран и тарифов
- Кэширование данных
- Цветной вывод

**Запуск:**
```bash
python ui.py
```

### main.py
**CLI интерфейс на базе Click**
- Команды: countries, tariffs, cheapest, help-info
- Поддержка параметров --country, --top
- Табличный вывод
- Подходит для скриптов

**Запуск:**
```bash
python main.py [КОМАНДА] [ПАРАМЕТРЫ]
```

### onlinesim_api.py
**Модуль для работы с API OnlineSim**

Классы и методы:
- `OnlineSimAPI` - основной класс
- `get_tariffs()` - получение данных от API
- `parse_countries()` - парсинг стран
- `parse_services()` - парсинг тарифов
- `get_all_countries()` - все страны
- `get_cheapest_services()` - самые дешевые

### config.py
**Конфигурация приложения**
- Класс `Config`
- Загрузка .env файлов
- Константы (BASE_URL, USER_ID, API_KEY)
- Утилиты (timestamp, signature)

## Документация

### README.md
Основная документация с описанием установки и использования

### QUICKSTART.md
Быстрый старт для новых пользователей

### UI_GUIDE.md
Подробное руководство по интерактивному UI:
- Навигация
- Доступные функции
- Примеры использования
- Решение проблем

### FEATURES.md
Полный список возможностей:
- Сравнение режимов (UI vs CLI)
- Примеры использования
- Технические детали

### PROJECT_SUMMARY.md
Итоги проекта:
- Что реализовано
- Структура данных API
- Примеры вывода

## Запуск

### Windows
```bash
# Интерактивный UI
start_ui.bat

# Или
python ui.py

# CLI
python main.py countries
```

### Linux/Mac
```bash
# Интерактивный UI
chmod +x start_ui.sh
./start_ui.sh

# Или
python3 ui.py

# CLI
python3 main.py countries
```

## Зависимости

Из `requirements.txt`:
- `requests==2.31.0` - HTTP запросы
- `click==8.1.7` - CLI фреймворк
- `tabulate==0.9.0` - Таблицы
- `colorama==0.4.6` - Цвета в терминале
- `python-dotenv==1.0.0` - .env файлы
- `inquirer==3.1.3` - Интерактивное меню

## Размеры файлов

- `ui.py` - ~9 KB (интерактивный UI)
- `main.py` - ~5 KB (CLI)
- `onlinesim_api.py` - ~4 KB (API модуль)
- `config.py` - ~600 B (конфигурация)

## Команды для разработки

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Тестирование API
```bash
python test_api.py
```

### Отладка
```bash
python debug_api.py
python debug_api2.py
```

### Запуск UI
```bash
python ui.py
```

### Запуск CLI
```bash
python main.py --help
python main.py countries
python main.py cheapest --top 5
```

## Git

### Игнорируемые файлы (.gitignore)
- `.env` - секретные данные
- `__pycache__/` - Python кэш
- `.venv/` - виртуальное окружение
- `.idea/` - IDE настройки
- `*.pyc` - скомпилированные файлы

### Файлы в репозитории
- Весь исходный код
- Документация
- `.env.example` (без секретов)
- `requirements.txt`
- Скрипты запуска

## Поддерживаемые платформы

- ✅ Windows 10/11
- ✅ Linux (Ubuntu, Debian, etc.)
- ✅ macOS
- ✅ WSL (Windows Subsystem for Linux)

## Требования

- Python 3.7+
- pip
- Терминал с ANSI поддержкой
- Интернет-соединение
