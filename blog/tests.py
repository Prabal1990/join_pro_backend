from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Post, User


class HealthcheckTests(APITestCase):
    def test_healthcheck_returns_ok(self):
        response = self.client.get("/healthcheck")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), {"status": "ok"})


class UserApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create(username="alice", email="alice@example.com")
        self.list_url = "/api/v1/users/"
        self.detail_url = f"/api/v1/users/{self.user.id}/"

    def test_create_user(self):
        payload = {"username": "bob", "email": "bob@example.com"}
        response = self.client.post(self.list_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(response.data["username"], "bob")

    def test_create_user_duplicate_username_rejected(self):
        payload = {"username": "alice", "email": "other@example.com"}
        response = self.client.post(self.list_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_list_users(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_retrieve_user(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "alice")

    def test_retrieve_user_not_found(self):
        response = self.client.get("/api/v1/users/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_user(self):
        payload = {"username": "alice2", "email": "alice@example.com"}
        response = self.client.put(self.detail_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertEqual(self.user.username, "alice2")

    def test_delete_user(self):
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(User.objects.count(), 0)


class PostApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create(username="alice", email="alice@example.com")
        self.post = Post.objects.create(user=self.user, title="First post", content="Hello world")
        self.list_url = "/api/v1/posts/"
        self.detail_url = f"/api/v1/posts/{self.post.id}/"

    def test_create_post(self):
        payload = {"user": self.user.id, "title": "Second post", "content": "More content"}
        response = self.client.post(self.list_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 2)

    def test_user_can_have_multiple_posts(self):
        Post.objects.create(user=self.user, title="Second post", content="More")
        response = self.client.get(self.list_url)
        self.assertEqual(response.data["count"], 2)
        for item in response.data["results"]:
            self.assertEqual(item["user"], self.user.id)

    def test_list_posts(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_retrieve_post(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "First post")

    def test_update_post(self):
        payload = {"user": self.user.id, "title": "Updated title", "content": "Hello world"}
        response = self.client.put(self.detail_url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated title")

    def test_delete_post(self):
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Post.objects.count(), 0)
