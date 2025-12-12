# Тесты авторизации на сайте 

UI-тесты для проверки различных сценариев входа на [https://www.saucedemo.com](https://www.saucedemo.com) с использованием **Playwright**, **Page Object** и **Allure**.

## Покрытые сценарии
1. Успешный вход стандартного пользователя (`standard_user` / `secret_sauce`)
2. Попытка входа с неверным паролем
3. Попытка входа заблокированным пользователем (`locked_out_user`)
4. Попытка входа с пустыми полями
5. Вход пользователя с искусственными задержками (`performance_glitch_user`)

## Технологии
- Python 3.10
- Playwright (Chromium)
- pytest
- Allure
- Docker

## Запуск локально
```bash
pip install -r requirements.txt
playwright install chromium
pytest tests/ --alluredir=./allure-results -v
allure serve allure-results