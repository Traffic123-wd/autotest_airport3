from config1.conf import *
from library import *

@pytest.fixture
def open_main_page(page:Page):
    def open_page():
        # os.makedirs("videos", exist_ok=True)
        try:
            start_time = datetime.now()

            # 1. Загрузка главной страницы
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
    return open_page