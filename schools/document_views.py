
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsAdminRole

from .models import SchoolDocument
from .document_serializers import SchoolDocumentSerializer


class SchoolDocumentViewSet(viewsets.ModelViewSet):

    queryset = SchoolDocument.objects.select_related("school").all()

    serializer_class = SchoolDocumentSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            permissions = [IsAuthenticated]
        else:
            permissions = [IsAuthenticated, IsAdminRole]

        return [permission() for permission in permissions]

    def perform_create(self, serializer):
        serializer.save()
