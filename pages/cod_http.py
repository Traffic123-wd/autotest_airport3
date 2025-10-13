from config1.conf import *
from library import *

@pytest.fixture
def status_cod_http(page: Page):
    def open_status_cod_http():
        # os.makedirs("videos", exist_ok=True)
        try:
            start_time = datetime.now()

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
    return open_status_cod_http