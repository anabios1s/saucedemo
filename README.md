# SauceDemo UI Automation Framework

Фреймворк автоматизированного UI-тестирования интернет-магазина [SauceDemo](https://www.saucedemo.com/).

## Используемые технологии

- Python
- Selenium WebDriver
- Pytest
- Allure Report
- Git

## Реализованные подходы

- Page Object Model
- Chain of Invocations
- Value Object (dataclass)
- Параметризация тестов
- Pytest fixtures
- Явные ожидания
- Кроссбраузерное тестирование
- Headless-режим
- Автоматическое создание скриншотов при падении тестов

## Покрытие тестами

Проект содержит 10 тестовых функций и 16 тестовых случаев с учётом параметризации.

Проверяемая функциональность:

- Успешная и неуспешная авторизация.
- Отображение каталога товаров.
- Сортировка товаров по цене.
- Добавление и удаление товаров из корзины.
- Валидация обязательных полей покупателя.
- Расчёт итоговой стоимости заказа.
- Полный E2E-сценарий покупки товара.

## Подготовка окружения

Необходимо установить Python, Google Chrome и Mozilla Firefox.

Создание виртуального окружения:

```powershell
python -m venv .venv
```

Активация виртуального окружения в Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Установка зависимостей:

```powershell
pip install -r requirements.txt
```

Для формирования HTML-отчётов дополнительно необходимо установить Java и Allure Commandline (Allure Report 2).

## Запуск тестов

Запуск всех тестов:

```powershell
pytest tests/ -v
```

Запуск в Chrome:

```powershell
pytest tests/ -v --browser=chrome
```

Запуск в Firefox:

```powershell
pytest tests/ -v --browser=firefox
```

Запуск в headless-режиме:

```powershell
pytest tests/ -v --browser=chrome --headless
```

## Параметры запуска

| Параметр | Назначение |
|---|---|
| --browser | Выбор браузера: chrome или firefox |
| --headless | Запуск без графического окна браузера |
| -v | Подробный вывод результатов |

По умолчанию используется Chrome, если браузер не задан через переменную окружения BROWSER.

## Allure Report

Сбор результатов тестирования:

```powershell
pytest tests/ -v --alluredir=allure-results --clean-alluredir
```

Формирование и открытие отчёта:

```powershell
allure serve allure-results
```

Отчёт содержит названия и описания тестов, уровни критичности, шаги выполнения, параметры тестовых случаев и скриншоты при падении тестов, если браузер доступен.

## Структура проекта

- config/ — настройки фреймворка.
- models/ — модели тестовых данных.
- pages/ — классы Page Object.
- tests/ — автоматизированные тесты.
- conftest.py — фикстуры, параметры запуска и pytest hooks.
- pytest.ini — конфигурация pytest.
- requirements.txt — зависимости проекта.
- README.md — документация проекта.