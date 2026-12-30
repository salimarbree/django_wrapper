from rest_framework.routers import DefaultRouter

from .views import IntegrationViewSet

router = DefaultRouter()
router.register("integrations", IntegrationViewSet, basename="website-integration")

urlpatterns = router.urls
