from rest_framework.routers import DefaultRouter

from .views import TutorialViewSet

router = DefaultRouter()
router.register("tutorials", TutorialViewSet, basename="website-tutorial")

urlpatterns = router.urls
