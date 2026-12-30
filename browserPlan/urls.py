from rest_framework.routers import DefaultRouter

from .views import BrowserPlanViewSet

router = DefaultRouter()
router.register("browser-plans", BrowserPlanViewSet, basename="website-browser-plan")

urlpatterns = router.urls
