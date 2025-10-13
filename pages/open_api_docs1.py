from config1.conf import *
from library import *

@pytest.fixture
def open_api(page: Page):
    def open_api_docs():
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
            assert page.url == "https://airportgap.com/docs", f"Неверный URL: {page.title()}"
            assert page.locator("h1").is_visible(), "Заголовок не найден"
            print(f" ✓ Документация загружена")

            # 3. Возврат на главную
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
            # page.screenshot(path=f"error_{timestamp}.png")
            print(f"🔴 Ошибка: {e}\nURL: {page.url}\nTitle: {page.title()}")
            raise
    return open_api_docs