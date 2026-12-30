from rest_framework.routers import DefaultRouter

from .views import FAQViewSet

router = DefaultRouter()
router.register("faqs", FAQViewSet, basename="website-faq")

urlpatterns = router.urls
