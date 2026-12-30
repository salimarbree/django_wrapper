from rest_framework.routers import DefaultRouter

from .views import AppDownloadViewSet

router = DefaultRouter()
router.register("app-downloads", AppDownloadViewSet, basename="website-app-download")

urlpatterns = router.urls
