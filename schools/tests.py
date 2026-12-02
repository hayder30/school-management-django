
from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase
from rest_framework import status
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import SchoolDocument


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

class SchoolDocumentTests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="documentadmin",
            password="StrongPass2026!",
            role=User.Role.ADMIN,
        )

        self.user = User.objects.create_user(
            username="documentuser",
            password="StrongPass2026!",
        )

        self.school = School.objects.create(
            name="Document School",
            address="Tunis",
            student_count=200,
        )

    def test_admin_can_upload_document(self):
        self.client.force_authenticate(user=self.admin)

        uploaded_file = SimpleUploadedFile(
            "school.pdf",
            b"%PDF-1.4 Test document content",
            content_type="application/pdf",
        )

        response = self.client.post(
            "/api/documents/",
            {
                "school": self.school.id,
                "title": "School Document",
                "file": uploaded_file,
            },
            format="multipart",
        )

        self.assertEqual(response.status_code, 201)

        self.assertEqual(
            SchoolDocument.objects.count(),
            1
        )

    def test_normal_user_cannot_upload_document(self):
        self.client.force_authenticate(user=self.user)

        uploaded_file = SimpleUploadedFile(
            "school.pdf",
            b"%PDF-1.4 Test document content",
            content_type="application/pdf",
        )

        response = self.client.post(
            "/api/documents/",
            {
                "school": self.school.id,
                "title": "Unauthorized document",
                "file": uploaded_file,
            },
            format="multipart",
        )

        self.assertEqual(response.status_code, 403)

    def test_upload_rejects_large_file(self):
        self.client.force_authenticate(user=self.admin)

        uploaded_file = SimpleUploadedFile(
            "large.pdf",
            b"x" * (10 * 1024 * 1024 + 1),
            content_type="application/pdf",
        )

        response = self.client.post(
            "/api/documents/",
            {
                "school": self.school.id,
                "title": "Large document",
                "file": uploaded_file,
            },
            format="multipart",
        )

        self.assertEqual(response.status_code, 400)

