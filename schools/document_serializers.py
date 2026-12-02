
from rest_framework import serializers

from .models import SchoolDocument


class SchoolDocumentSerializer(serializers.ModelSerializer):

    class Meta:
        model = SchoolDocument
        fields = [
            "id",
            "school",
            "title",
            "file",
            "uploaded_at",
        ]

        read_only_fields = ["id", "uploaded_at"]

    def validate_file(self, value):
        max_size = 10 * 1024 * 1024

        if value.size > max_size:
            raise serializers.ValidationError(
                "Le fichier ne doit pas dépasser 10 MB."
            )

        return value
