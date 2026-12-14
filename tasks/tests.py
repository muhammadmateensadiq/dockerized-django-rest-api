from rest_framework.test import APITestCase
from rest_framework import status
from .models import Task


class TaskAPITest(APITestCase):

    def test_create_task(self):
        data = {
            "title": "Learn Docker",
            "description": "Practice Docker containers",
            "completed": False
        }

        response = self.client.post(
            "/api/tasks/",
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(Task.objects.count(), 1)

    def test_get_tasks(self):
        Task.objects.create(title="Learn Django")

        response = self.client.get("/api/tasks/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )