# 10_yandex_api_stand_tests

# Проект автотестов API Яндекс.Прилавок

Набор автотестов для проверки API создания пользователей и подарочных наборов (kits) сервиса Яндекс.Прилавок. Тесты написаны на Python с использованием библиотеки `requests` и фреймворка `pytest`.

## Описание

Проект проверяет два эндпоинта API:

| Метод | Эндпоинт | Назначение |
|-------|----------|------------|
| POST | `/api/v1/users` | Создание нового пользователя |
| POST | `/api/v1/kits` | Создание продуктового набора |

Тесты покрывают позитивные и негативные сценарии создания набора:
- граничные значения длины поля `name` (1, 511, 512 символов);
- допустимые символы (латиница, кириллица, спецсимволы, пробелы, цифры);
- отсутствие поля `name` в теле запроса;
- неверный тип данных поля `name`.

## Структура проекта

```
_10_yandex_api_stand_tests/
├── configuration.py            # URL стенда и пути к эндпоинтам
├── data.py                     # Тестовые данные (заголовки, тела запросов)
├── sender_stand_request.py     # Отправка HTTP-запросов
├── create_kit_name_kit_test.py # Основной файл с тестами
└── README.md                   # Документация
```

### Описание модулей

- **`configuration.py`** — хранит `BASE_URL` тестового стенда, а также пути `USER_PATH` и `KITS_PATH` к соответствующим эндпоинтам.
- **`data.py`** — содержит `HEADERS`, `USER_DATA` (данные для регистрации пользователя) и `KIT_DATA` (шаблон тела для создания набора).
- **`sender_stand_request.py`** — две функции отправки запросов: `post_new_user(body)` и `post_main_kits(name, token)`.
- **`create_kit_name_kit_test.py`** — тесты, вспомогательные функции `get_user_token`, `positive_assert_get_status_code_201`, `negative_assert_get_status_code_400`.

## Требования

- Python 3.8+
- pip
- Виртуальное окружение (рекомендуется)

## Запуск тестов

**Запустить все тесты:**

```bash
pytest
```

**Запустить конкретный файл:**

```bash
pytest create_kit_name_kit_test.py
```

**Запустить конкретный тест:**

```bash
pytest create_kit_name_kit_test.py::test_create_kit_1_letter_in_name_get_success_response
```

**Запустить с подробным выводом:**

```bash
pytest -v
```

**Запустить с отчётом о покрытии (если установлен pytest-cov):**

```bash
pytest --cov=. --cov-report=term-missing
```

## Список тестов

| № | Название теста | Ожидаемый код | Описание |
|---|----------------|---------------|----------|
| 1 | `test_create_kit_1_letter_in_name_get_success_response` | 201 | Успешное создание набора с именем из 1 символа |
| 2 | `test_create_kit_511_letter_in_name_get_success_response` | 201 | Успешное создание набора с именем из 511 символов (максимум) |
| 3 | `test_create_kit_0_letter_in_name_get_error_response` | 400 | Ошибка при пустом имени |
| 4 | `test_create_kit_512_letter_in_name_get_error_response` | 400 | Ошибка при превышении допустимой длины |
| 5 | `test_create_kit_english_letters_in_name_get_success_response` | 201 | Успешное создание набора с латиницей |
| 6 | `test_create_kit_russian_letters_in_name_get_success_response` | 201 | Успешное создание набора с кириллицей |
| 7 | `test_create_kit_special_symbol_in_name_get_success_response` | 201 | Успешное создание набора со спецсимволами |
| 8 | `test_create_kit_spaces_in_name_get_success_response` | 201 | Успешное создание набора с пробелами |
| 9 | `test_create_kit_numbers_in_name_get_success_response` | 201 | Успешное создание набора с цифрами |
| 10 | `test_create_kit_no_name_get_error_response` | 400 | Ошибка при отсутствии поля `name` |
| 11 | `test_create_kit_number_in_name_get_error_response` | 400 | Ошибка при передаче числа вместо строки |


## Вспомогательные функции

### `get_user_token()`

Создаёт нового пользователя и возвращает его токен авторизации:

```python
def get_user_token():
    res = sender_stand_request.post_new_user(data.USER_DATA)
    json_data = res.json()
    return json_data["authToken"]
```

### `positive_assert_get_status_code_201(name)`

Проверяет, что создание набора прошло успешно:

```python
def positive_assert_get_status_code_201(name):
    res = sender_stand_request.post_main_kits(name, get_user_token())
    json_data = res.json()
    assert res.status_code == 201
    assert json_data["name"] == name
```

### `negative_assert_get_status_code_400(body)`

Проверяет, что сервер вернул ошибку 400:

```python
def negative_assert_get_status_code_400(body):
    res = sender_stand_request.post_main_kits(body, get_user_token())
    assert res.status_code == 400
```

## Автор
Татьяна Мирошниченко
Студент курса «Инженер по тестированию расширенный» Яндекс.Практикум.
