import os
import allure
from datetime import datetime
import pytest
from playwright.sync_api import sync_playwright
from pytest_playwright.pytest_playwright import browser


def test_open_page():
    #os.makedirs("videos", exist_ok=True)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            #1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()

            # 2. Возврат на главную
            print("🟢 Шаг 2: Возврат на главную страницу")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")

    except Exception as e:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise

def test_open_api_docs():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            #1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()
            print(f" ✓ Главная страница загружена: {page.title()}")

            #2. Нажатие на кнопку "Api Documention"
            print("🟢 Шаг 2: Переход в документацию")
            page.get_by_text("API Documention").click()
            page.wait_for_url("https://airportgap.com/docs")
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.title()}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена: {page.title()}")

            #3. Возврат на главную
            print("🟢 Шаг 3: Возврат на главную страницу")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')
            assert page.url == "https://airportgap.com/", f"Неверный URL: {page.url}"
            assert "Airport Gap" in page.title(), f"Неверный title: {page.title()}"
            assert page.locator("h1").is_visible()
            print(f" ✓ Успешный возврат на главную: {page.title()}")

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")

    except Exception as e:
        #page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise

def test_open_authentication():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            #1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()
            print(f" ✓ Главная страница загружена: {page.title()}")

            #2. Нажатие на кнопку "Api Documention"
            print("🟢 Шаг 2: Переход в документацию")
            page.get_by_text("API Documention").click()
            page.wait_for_url("https://airportgap.com/docs")
            response = page.goto(page.url)
            assert response.ok, f"Ошибка загрузки документации. Статус: {response.status}"
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.url}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена. Статус: {response.status}")
            print(f" ✓ URL: {page.url}")

            #3. Раздел Authentication
            print("🟢 Шаг 3: Открытие раздела Authentication")
            page.get_by_role("link", name="Authentication").click()
            page.wait_for_url("https://airportgap.com/docs#authentication")
            assert page.url == "https://airportgap.com/docs#authentication"
            assert page.locator("#authentication").is_visible()
            print(f" ✓ Нажатие на кнопку Authentication прошло успешно")
            print(f" ✓ URL: {page.url}")

            #4. Возврат на главную
            print("🟢 Шаг 4: Возврат на главную страницу")
            page.goto("https://airportgap.com/docs")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')
            assert page.url == "https://airportgap.com/", f"Неверный URL: {page.url}"
            assert "Airport Gap" in page.title(), f"Неверный title: {page.title()}"
            assert page.locator("h1").is_visible()
            print(f" ✓ Успешный возврат на главную")

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")

    except Exception as e:
        #page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise

def test_open_base_url():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            #1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()
            print(f" ✓ Главная страница загружена: {page.title()}")

            #2. Нажатие на кнопку "Api Documention"
            print("🟢 Шаг 2: Переход в документацию")
            page.get_by_text("API Documention").click()
            page.wait_for_url("https://airportgap.com/docs")
            response = page.goto(page.url)
            assert response.ok, f"Ошибка загрузки документации. Статус: {response.status}"
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.url}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена. Статус: {response.status}")
            print(f" ✓ URL: {page.url}")

            #3. Раздел Base URL
            print("🟢 Шаг 3: Открытие раздела Base URL")
            page.get_by_role("link", name="Base URL").click()
            page.wait_for_url("https://airportgap.com/docs#base_url")
            assert page.url == "https://airportgap.com/docs#base_url"
            assert page.locator("#base_url").is_visible()
            print(f" ✓ Нажатие на кнопку Authentication прошло успешно")
            print(f" ✓ URL: {page.url}")

            #4. Возврат на главную
            print("🟢 Шаг 4: Возврат на главную страницу")
            page.goto("https://airportgap.com/docs")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')
            assert page.url == "https://airportgap.com/", f"Неверный URL: {page.url}"
            assert "Airport Gap" in page.title(), f"Неверный title: {page.title()}"
            assert page.locator("h1").is_visible()
            print(f" ✓ Успешный возврат на главную")

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")

    except Exception as e:
        #page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise

def test_open_responses():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            #1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()
            print(f" ✓ Главная страница загружена: {page.title()}")

            #2. Нажатие на кнопку "Api Documention"
            print("🟢 Шаг 2: Переход в документацию")
            page.get_by_text("API Documention").click()
            page.wait_for_url("https://airportgap.com/docs")
            response = page.goto(page.url)
            assert response.ok, f"Ошибка загрузки документации. Статус: {response.status}"
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.url}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена. Статус: {response.status}")
            print(f" ✓ URL: {page.url}")

            #3. Раздел Responses
            print("🟢 Шаг 3: Открытие раздела Responses")
            page.get_by_role("link", name="Responses").click()
            page.wait_for_url("https://airportgap.com/docs#responses")
            assert page.url == "https://airportgap.com/docs#responses"
            assert page.locator("#base_url").is_visible()
            print(f" ✓ Нажатие на кнопку Responses прошло успешно")
            print(f" ✓ URL: {page.url}")

            #4. Возврат на главную
            print("🟢 Шаг 4: Возврат на главную страницу")
            page.goto("https://airportgap.com/docs")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')
            assert page.url == "https://airportgap.com/", f"Неверный URL: {page.url}"
            assert "Airport Gap" in page.title(), f"Неверный title: {page.title()}"
            assert page.locator("h1").is_visible()
            print(f" ✓ Успешный возврат на главную")

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")

    except Exception as e:
        #page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise

def test_open_errors():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            #1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()
            print(f" ✓ Главная страница загружена: {page.title()}")

            #2. Нажатие на кнопку "Api Documention"
            print("🟢 Шаг 2: Переход в документацию")
            page.get_by_text("API Documention").click()
            page.wait_for_url("https://airportgap.com/docs")
            response = page.goto(page.url)
            assert response.ok, f"Ошибка загрузки документации. Статус: {response.status}"
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.url}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена. Статус: {response.status}")
            print(f" ✓ URL: {page.url}")

            #3. Раздел Errors
            print("🟢 Шаг 3: Открытие раздела Errors")
            page.get_by_role("link", name="Errors").click()
            page.wait_for_url("https://airportgap.com/docs#errors")
            assert page.url == "https://airportgap.com/docs#errors"
            assert page.locator("#errors").is_visible()
            print(f" ✓ Нажатие на кнопку Errors прошло успешно")
            print(f" ✓ URL: {page.url}")

            #4. Возврат на главную
            print("🟢 Шаг 4: Возврат на главную страницу")
            page.goto("https://airportgap.com/docs")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')
            assert page.url == "https://airportgap.com/", f"Неверный URL: {page.url}"
            assert "Airport Gap" in page.title(), f"Неверный title: {page.title()}"
            assert page.locator("h1").is_visible()
            print(f" ✓ Успешный возврат на главную")

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")

    except Exception as e:
        #page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise


def test_open_status_cod_http():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            # 1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()
            print(f" ✓ Главная страница загружена: {page.title()}")

            # 2. Нажатие на кнопку "Api Documention"
            print("🟢 Шаг 2: Переход в документацию")
            page.get_by_text("API Documention").click()
            page.wait_for_url("https://airportgap.com/docs")
            response = page.goto(page.url)
            assert response.ok, f"Ошибка загрузки документации. Статус: {response.status}"
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.url}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена. Статус: {response.status}")
            print(f" ✓ URL: {page.url}")

            # 3. Раздел Errors
            print("🟢 Шаг 3: Открытие раздела HTTP Status Codes")
            page.get_by_role("link", name="HTTP Status Codes", exact=True).click()
            page.wait_for_url("https://airportgap.com/docs#http_status_codes")
            assert page.url == "https://airportgap.com/docs#http_status_codes"
            assert page.locator("#http_status_codes").is_visible()
            print(f" ✓ Нажатие на кнопку HTTP Status Codes прошло успешно")
            print(f" ✓ URL: {page.url}")

            # 4. Возврат на главную
            print("🟢 Шаг 4: Возврат на главную страницу")
            page.goto("https://airportgap.com/docs")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')
            assert page.url == "https://airportgap.com/", f"Неверный URL: {page.url}"
            assert "Airport Gap" in page.title(), f"Неверный title: {page.title()}"
            assert page.locator("h1").is_visible()
            print(f" ✓ Успешный возврат на главную")

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")

    except Exception as e:
        # page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise


def test_open_pagination():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            start_time = datetime.now()
            page.set_default_timeout(15000)

            # 1. Загрузка главной страницы
            print("\n🟢 Шаг 1: Загрузка главной страницы")
            response = page.goto("https://airportgap.com")
            assert response.ok, f"Ошибка загрузки. Статус: {response.status}"
            assert "Airport Gap" in page.title()
            assert page.locator("h1").is_visible()
            print(f" ✓ Главная страница загружена: {page.title()}")

            # 2. Нажатие на кнопку "Api Documention"
            print("🟢 Шаг 2: Переход в документацию")
            page.get_by_text("API Documention").click()
            page.wait_for_url("https://airportgap.com/docs")
            response = page.goto(page.url)
            assert response.ok, f"Ошибка загрузки документации. Статус: {response.status}"
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.url}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена. Статус: {response.status}")
            print(f" ✓ URL: {page.url}")

            # 3. Раздел Pagination
            print("🟢 Шаг 3: Открытие раздела Pagination")
            page.get_by_role("link", name="Pagination", exact=True).click()
            page.wait_for_url("https://airportgap.com/docs#pagination")
            assert page.url == "https://airportgap.com/docs#pagination"
            assert page.locator("#rate_limiting").is_visible()
            print(f" ✓ Нажатие на кнопку Pagination прошло успешно")
            print(f" ✓ URL: {page.url}")

            # 4. Возврат на главную
            print("🟢 Шаг 4: Возврат на главную страницу")
            page.goto("https://airportgap.com/docs")
            page.goto("https://airportgap.com")
            page.wait_for_load_state('domcontentloaded')
            assert page.url == "https://airportgap.com/", f"Неверный URL: {page.url}"
            assert "Airport Gap" in page.title(), f"Неверный title: {page.title()}"
            assert page.locator("h1").is_visible()
            print(f" ✓ Успешный возврат на главную")

            print("\n✅ Тест успешно завершен!")
            print(f"⏱ Время выполнения: {datetime.now() - start_time}")
            print(f"Final URL: {page.url}")
            print(f"Page Title: {page.title()}")
            print(f" ✓ URL: {page.url}")


    except Exception as e:
        # page.screenshot(path=f"error_{timestamp}.png")
        print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
        raise
