
Автоматизированное тестирование веб-приложения [SauceDemo (Swag Labs)](https://www.saucedemo.com/) на стеке **Selenium + Pytest + Page Object Model**. Включает генерацию Allure-отчётов, фикстуры для скриншотов при падениях и Docker-контейнер для изолированного запуска.



---

##  Функционал
- Авторизация (успешный/неуспешный вход, блокировка)
- Проверка каталога, фильтрация товаров, добавление в корзину
- Оформление заказа (Checkout Flow)
- Page Object Model (POM) для переиспользования локаторов и логики
- Автоматические скриншоты при падении тестов
- Allure-отчёты с шагами, логами и историей запусков
- Docker-образ для воспроизводимого окружения
- араметризация данных (`pytest.mark.parametrize`)

---

## Технологии
| Компонент | Библиотека / Инструмент |
|-----------|-------------------------|
| Язык | Python 3.9+ |
| Автоматизация | Selenium WebDriver |
| Тест-раннер | Pytest |
| Паттерн | Page Object Model (POM) |
| Отчёты | Allure-Pytest |
| Контейнеризация | Docker, Dockerfile |
| Ожидания | WebDriverWait + Expected Conditions |

---

## Установка и запуск

### 1. Клонирование
```bash
git clone https://github.com/RomahaPoleha/test_saucedemo.git
cd test_saucedemo
```
### 2. Виртуальное окружение
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```
### 3. Зависимости
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 4. Запуск тестов
```bash
# Все тесты
pytest

# Только smoke-тесты
pytest -m "smoke" -v

# С генерацией Allure
pytest --alluredir=allure-results
allure serve allure-results
```

### 5. Запуск в Docker
```bash
docker build -t saucedemo-tests .
docker run --rm saucedemo-tests
```