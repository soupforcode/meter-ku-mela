from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

User = get_user_model()


class SignupTest(TestCase):
    def test_signup_page_loads(self):
        response = Client().get(reverse("accounts:signup"))
        self.assertEqual(response.status_code, 200)

    def test_signup_creates_user_and_logs_in(self):
        client = Client()
        response = client.post(
            reverse("accounts:signup"),
            {"username": "newuser", "email": "new@test.com", "password1": "Str0ng!Pass", "password2": "Str0ng!Pass"},
        )
        self.assertRedirects(response, reverse("core:home"))
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_signup_requires_email(self):
        response = Client().post(
            reverse("accounts:signup"),
            {"username": "nomail", "email": "", "password1": "Str0ng!Pass", "password2": "Str0ng!Pass"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="nomail").exists())


class LoginTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="Str0ng!Pass")

    def test_login_page_loads(self):
        response = Client().get(reverse("accounts:login"))
        self.assertEqual(response.status_code, 200)

    def test_login_authenticates_user(self):
        client = Client()
        response = client.post(reverse("accounts:login"), {"username": "testuser", "password": "Str0ng!Pass"})
        self.assertRedirects(response, "/")

    def test_login_rejects_bad_password(self):
        response = Client().post(reverse("accounts:login"), {"username": "testuser", "password": "wrong"})
        self.assertEqual(response.status_code, 200)


class LogoutTest(TestCase):
    def test_logout_redirects(self):
        user = User.objects.create_user(username="testuser", password="Str0ng!Pass")
        client = Client()
        client.force_login(user)
        response = client.post(reverse("accounts:logout"))
        self.assertRedirects(response, "/")
