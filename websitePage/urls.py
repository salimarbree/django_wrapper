from rest_framework.routers import DefaultRouter

from .views import WebsitePageViewSet

router = DefaultRouter()
router.register("pages", WebsitePageViewSet, basename="website-page")

urlpatterns = router.urls
