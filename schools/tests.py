
from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase
from rest_framework import status

from .models import School

User = get_user_model()


class SchoolCRUDTests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="admin",
            password="StrongPass2026!",
            role=User.Role.ADMIN,
        )

        self.user = User.objects.create_user(
            username="normaluser",
            password="StrongPass2026!",
        )

        self.school = School.objects.create(
            name="School A",
            address="Tunis",
            student_count=500,
        )

    def test_list_schools(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/schools/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_school_as_admin(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.post(
            "/api/schools/",
            {
                "name": "School B",
                "address": "Ariana",
                "student_count": 300,
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(School.objects.filter(name="School B").exists())

    def test_update_school(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.patch(
            f"/api/schools/{self.school.id}/",
            {"student_count": 700},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.school.refresh_from_db()
        self.assertEqual(self.school.student_count, 700)

    def test_delete_school(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.delete(
            f"/api/schools/{self.school.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(School.objects.filter(id=self.school.id).exists())

    def test_normal_user_cannot_create_school(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            "/api/schools/",
            {
                "name": "Unauthorized School",
                "address": "Tunis",
                "student_count": 100,
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
        )
