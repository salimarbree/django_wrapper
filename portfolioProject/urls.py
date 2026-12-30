from rest_framework.routers import DefaultRouter

from .views import PortfolioProjectViewSet

router = DefaultRouter()
router.register("portfolio", PortfolioProjectViewSet, basename="website-portfolio")

urlpatterns = router.urls
