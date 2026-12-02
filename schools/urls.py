
from rest_framework.routers import DefaultRouter

from .views import SchoolViewSet
from .document_views import SchoolDocumentViewSet


router = DefaultRouter()

router.register(
    "schools",
    SchoolViewSet,
    basename="school"
)

router.register(
    "documents",
    SchoolDocumentViewSet,
    basename="document"
)

urlpatterns = router.urls
