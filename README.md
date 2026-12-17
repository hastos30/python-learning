# 🐍 python-learning

Учебный репозиторий: путь от основ Python до уровня
**Junior Python Backend Developer**. Здесь живёт код уроков, заданий и
мини-проектов, а также план и прогресс обучения.

Учебный веб-проект — сервис онлайн-записи в барбершоп — живёт в
отдельном репозитории `barbershop` (появится в уроке 8.1).

---

## Навигация

| Файл                         | Что внутри                                          |
|------------------------------|-----------------------------------------------------|
| [PLAN.md](PLAN.md)           | полный план: модули и уроки, пройденное — галочками |
| [PROGRESS.md](PROGRESS.md)   | где я сейчас, следующие уроки, слабые места         |
| [GLOSSARY.md](GLOSSARY.md)   | термины и их определения                            |
| `.gitignore`                 | что Git не отслеживает                              |

## Стек

- Python 3.14
- VS Code (расширения Python, Pylance, Ruff)
- Git + GitHub
- По ходу обучения: pytest, ruff, SQLite
- В `barbershop`: Django, Django REST Framework, PostgreSQL, Docker,
  GitHub Actions

---

## Структура репозитория

```
python-learning/
├── README.md
├── PLAN.md
├── PROGRESS.md
├── GLOSSARY.md
├── .gitignore
├── .venv/                        # виртуальное окружение (не в Git)
├── module_00_setup/
│   └── hello.py
├── module_01_basics/
│   ├── lesson_01_how_python_runs/
│   │   ├── lecture.py            # код, который пишем вместе на лекции
│   │   ├── task_1.py
│   │   ├── task_2.py
│   │   └── task_3.py
│   ├── lesson_02_operators/
│   ├── ...
│   └── mini_project_todo/
├── module_02_structure/
├── module_03_oop/
├── module_04_quality/
├── module_05_internals/
├── module_06_databases/
├── module_07_web/
├── module_12_final/              # 12.1, 12.5–12.7; модули 8–11 — в barbershop
└── algorithms/                   # задачи на алгоритмы, с модуля 2
```

**Правила имён:**

- папки и файлы — `snake_case`, только латиница;
- модуль — `module_NN_topic`, урок — `lesson_NN_topic`, где `NN` — номер
  урока внутри модуля (`01`, `02`, …);
- мини-проект — `mini_project_<name>/`;
- задача на алгоритмы — `algorithms/<task_name>.py`, например
  `algorithms/two_sum.py`;
- отдельных README и отчётов по урокам не создаём.

## Как запускать код

```bash
source .venv/bin/activate      # включить виртуальное окружение
python module_01_basics/lesson_01_how_python_runs/lecture.py
deactivate                     # выключить окружение
```

Или кнопкой ▶ **Run Python File** в VS Code — он использует интерпретатор
из `.venv`, выбранный через «Python: Select Interpreter».

---
## Первый запуск после клонирования

```bash
# Клонируем репозиторий на компьютер и переходим в папку проекта
cd ~
mkdir -p projects/
cd projects/
git clone git@github.com:hastos30/python-learning.git
cd python-learning

# Создаём виртуальное окружение (изолированную среду для проекта)
python3 -m venv .venv

# Активируем окружение (для Linux/macOS; на виндовс: .venv\Scripts\activate)
source .venv/bin/activate

# Запускаем текстовый скрипт проверки настройки
python3 module_00_setup/hello.py

```
---

## Правила коммитов

Формат — [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>
```

| type       | Когда использовать                                              |
|------------|-----------------------------------------------------------------|
| `feat`     | новый код: примеры с лекции, решение задания, новая возможность |
| `fix`      | исправление ошибки, в том числе по итогам ревью                 |
| `refactor` | улучшение кода без изменения поведения                          |
| `style`    | только форматирование, логика не меняется                       |
| `test`     | тесты                                                           |
| `docs`     | README, PLAN, PROGRESS, GLOSSARY                                |
| `chore`    | служебное: `.gitignore`, настройки, зависимости                 |

**scope** — номер урока (`1.3`), имя мини-проекта (`todo`) или `algo`
для задач на алгоритмы. Для изменений, которые не относятся к
конкретному уроку, scope опускаем. В `barbershop` scope — имя
Django-приложения: `feat(booking): ...`.

**Правила:**

1. Пишем на английском в повелительном наклонении (imperative mood):
   `add`, `fix`, `update` — а не `added`, `fixes`. Проверка: фраза
   «If applied, this commit will …» + твой subject должна звучать
   правильно.
2. После двоеточия — с маленькой буквы, без точки в конце, до 72 символов
   (лучше до 50).
3. Один коммит — одно логическое изменение.
4. Нерабочий код в `main` не коммитим.
5. Нужны подробности — добавляем тело коммита после пустой строки
   (`git commit` без `-m` откроет редактор).

**Примеры:**

```
chore: initialize repository structure
chore: add .gitignore for python and pycharm
feat(1.3): add lecture examples for string slicing
feat(1.3): solve task 2 - word counter
fix(1.3): handle empty input in task 1
refactor(todo): extract menu rendering into a function
test(4.3): add tests for discount calculation
feat(algo): solve two sum
docs: update progress after lesson 1.3
```

### Ритм коммитов в уроке

1. Код лекции готов → `feat(X.Y): add lecture examples for ...`
2. Каждое задание → отдельный коммит.
3. Правки после ревью → `fix(X.Y): ...` или `refactor(X.Y): ...`
4. Урок принят → `docs: update progress after lesson X.Y` → push.

Push — как минимум перед просьбой о ревью и в конце урока.

---

## Ветки

| Этап            | Как работаем                                                   |
|-----------------|----------------------------------------------------------------|
| Модули 0–1      | прямо в `main`                                                 |
| С урока 2.1     | ветка на урок `lesson/<X.Y>-<topic>`, в конце — merge в `main` |
| С урока 4.1     | то же, но через Pull Request на GitHub                         |
| `algorithms/`   | до 4.1 — прямо в `main`, с 4.1 — ветка `algo/<name>` и PR      |
| `barbershop`    | `feature/<name>`, `fix/<name>`, PR с `Closes #<issue>`         |

Пример имени ветки: `lesson/2.4-files`.

---

## Стиль кода

Коротко — подробности в уроках:

- **PEP 8:** отступ 4 пробела, строка не длиннее 79 символов, две пустые
  строки между функциями и классами верхнего уровня, одна — между
  методами.
- **Имена:** `snake_case` — переменные, функции, модули, файлы;
  `PascalCase` — классы; `UPPER_CASE` — константы. Имя говорит, что
  внутри: `total_price`, а не `tp`.
- **Строки** форматируем f-строками: `f"Total: {total_price:.2f}"`.
- **Питонично (Pythonic):** функция, если класс не нужен; атрибуты
  читаем и меняем напрямую (`book.price`), `@property` — только когда
  нужна логика; `for item in items` вместо
  `for i in range(len(items))`; проверка пустоты через `if not items`;
  встроенные функции и стандартная библиотека вместо самописных
  велосипедов.
- **По мере прохождения:** docstrings (PEP 257) — с урока 1.8, аннотации
  типов — с 2.2, `if __name__ == "__main__":` — с 2.3, код проходит
  `ruff check` и `ruff format` — с модуля 4.
- **Язык:** весь код на английском — имена, строки, вывод, docstrings.
  Комментарии-заметки на русском допустимы только в `lecture.py`.
