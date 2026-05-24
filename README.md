# 📂 Async File Sorter

🇺🇦 [Українська](#-українська) · 🇬🇧 [English](#-english)

---

# 🇺🇦 Українська

Асинхронний Python-скрипт для автоматичного сортування файлів за розширенням. Використовує `asyncio` та `aiofiles` для паралельної обробки великої кількості файлів.

## Можливості

- Рекурсивно обходить вихідну папку та всі підпапки
- Розподіляє файли по підпапках цільової директорії за розширенням
- Обробляє всі файли **паралельно** через `asyncio.gather`
- Автоматично вирішує конфлікти імен (дописує лічильник)
- Файли без розширення потрапляють до папки `no_extension/`
- Логує кожну операцію та помилки без зупинки обробки

## Вимоги

- Python 3.8+
- [Pipenv](https://pipenv.pypa.io/)

## Встановлення

```bash
# Клонуйте або скопіюйте скрипт у папку проєкту, потім:
cd /шлях/до/папки

pipenv install
```

> `Pipfile` вже містить усі необхідні залежності (`aiofiles`).

## Використання

### Варіант 1 — через `pipenv run`

```bash
pipenv run python async_file_sorter.py --source ./my_files --output ./sorted
```

### Варіант 2 — через активоване середовище

```bash
pipenv shell
python async_file_sorter.py --source ./my_files --output ./sorted
```

### Аргументи

| Аргумент | Скорочення | Опис |
|---|---|---|
| `--source` | `-s` | Шлях до вихідної папки з файлами |
| `--output` | `-o` | Шлях до цільової папки для сортування |

## Приклад

Вхідна структура:

```
my_files/
├── report.pdf
├── photo.jpg
├── notes.txt
├── backup.txt
├── script.py
└── archive/
    ├── old.pdf
    └── data
```

Команда:

```bash
pipenv run python async_file_sorter.py -s ./my_files -o ./sorted
```

Результат:

```
sorted/
├── pdf/
│   ├── report.pdf
│   └── old.pdf
├── jpg/
│   └── photo.jpg
├── txt/
│   ├── notes.txt
│   └── backup.txt
├── py/
│   └── script.py
└── no_extension/
    └── data
```

## Структура проєкту

```
.
├── async_file_sorter.py   # основний скрипт
├── Pipfile                # залежності
├── Pipfile.lock           # зафіксовані версії
└── README.md
```

---

# 🇬🇧 English

An asynchronous Python script that automatically sorts files by their extension. Uses `asyncio` and `aiofiles` to process large numbers of files in parallel.

## Features

- Recursively traverses the source folder and all its subfolders
- Distributes files into subfolders of the destination directory based on extension
- Processes all files **in parallel** via `asyncio.gather`
- Automatically resolves name conflicts (appends a counter)
- Files without an extension are placed in the `no_extension/` folder
- Logs every operation and errors without interrupting the overall process

## Requirements

- Python 3.8+
- [Pipenv](https://pipenv.pypa.io/)

## Installation

```bash
# Copy the script into your project folder, then:
cd /path/to/folder

pipenv install
```

> The `Pipfile` already includes all required dependencies (`aiofiles`).

## Usage

### Option 1 — via `pipenv run`

```bash
pipenv run python async_file_sorter.py --source ./my_files --output ./sorted
```

### Option 2 — via activated environment

```bash
pipenv shell
python async_file_sorter.py --source ./my_files --output ./sorted
```

### Arguments

| Argument | Shorthand | Description |
|---|---|---|
| `--source` | `-s` | Path to the source folder containing files |
| `--output` | `-o` | Path to the destination folder for sorted files |

## Example

Input structure:

```
my_files/
├── report.pdf
├── photo.jpg
├── notes.txt
├── backup.txt
├── script.py
└── archive/
    ├── old.pdf
    └── data
```

Command:

```bash
pipenv run python async_file_sorter.py -s ./my_files -o ./sorted
```

Result:

```
sorted/
├── pdf/
│   ├── report.pdf
│   └── old.pdf
├── jpg/
│   └── photo.jpg
├── txt/
│   ├── notes.txt
│   └── backup.txt
├── py/
│   └── script.py
└── no_extension/
    └── data
```

## Project Structure

```
.
├── async_file_sorter.py   # main script
├── Pipfile                # dependencies
├── Pipfile.lock           # locked versions
└── README.md
```