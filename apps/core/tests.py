from django.test import Client, TestCase
from django.urls import reverse


class HealthCheckTest(TestCase):
    def test_health_check_returns_ok(self):
        client = Client()
        response = client.get(reverse("core:health-check"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})


class HomeViewTest(TestCase):
    def test_home_page_loads(self):
        client = Client()
        response = client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Starter Kit")
