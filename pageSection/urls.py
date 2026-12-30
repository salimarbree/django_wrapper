from rest_framework.routers import DefaultRouter

from .views import PageSectionViewSet

router = DefaultRouter()
router.register("sections", PageSectionViewSet, basename="website-section")

urlpatterns = router.urls
