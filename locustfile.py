from locust import HttpUser, task, between
import random

#from win32comext.adsi.demos.search import search


class AirportUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.airports = []
        self.get_airports()

    def get_airports(self):
        response = self.client.get("/airports")
        if response.status_code == 200:
            self.airports = response.json().get('data', [])

    @task(3)
    def get_airports_list(self):
        self.client.get("/airports")

    @task(2)
    def get_airport_by_id(self):
        if self.airports:
            airport = random.choice(self.airports)
            self.client.get(f"/airports/ {airport['id']}")

    @task(1)
    def search_airports(self):
        search_terms = ["london", "new york", "paris", "tokyo", "moscow", "berlin"]
        term = random.choice(search_terms)
        self.client.get(f"/airport?search={term}")

class SmokeTester(HttpUser):
    wait_time = between(5, 10)

    @task
    def check_main_endpoints(self):
        endpoints = [
            "/airports",
            "/docs",
            "/"
        ]
        for endpoint in endpoints:
            self.client.get(endpoint)
