from rest_framework.routers import DefaultRouter

from .views import SiteSettingViewSet

router = DefaultRouter()
router.register("settings", SiteSettingViewSet, basename="website-setting")

urlpatterns = router.urls
