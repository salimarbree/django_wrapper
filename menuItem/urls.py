from rest_framework.routers import DefaultRouter

from .views import NavigationItemViewSet

router = DefaultRouter()
router.register("menu-items", NavigationItemViewSet, basename="menu-item")

urlpatterns = router.urls
