"""Public read-only API routes. No login is required.

Mount point: /api/public/
Only records with is_visible=True are shown in lists.
"""

from rest_framework.routers import DefaultRouter

from appDownload.views import AppDownloadViewSet
from browserPlan.views import BrowserPlanViewSet
from event.views import EventViewSet
from faq.views import FAQViewSet
from integration.views import IntegrationViewSet
from mediaItem.views import MediaItemViewSet
from menuItem.views import NavigationItemViewSet
from office.views import OfficeViewSet
from pageSection.views import PageSectionViewSet
from portfolioProject.views import PortfolioProjectViewSet
from product.views import ProductViewSet
from service.views import ServiceViewSet
from technology.views import TechnologyViewSet
from tutorial.views import TutorialViewSet
from websitePage.views import WebsitePageViewSet

from .viewsets import PublicModelViewSet


def _public(base, name):
    return type(
        name,
        (PublicModelViewSet,),
        {"queryset": base.queryset, "serializer_class": base.serializer_class},
    )


router = DefaultRouter()
router.register(
    "menu-items", _public(NavigationItemViewSet, "PublicNavigationItemViewSet"),
    basename="public-menu-item",
)
router.register(
    "pages", _public(WebsitePageViewSet, "PublicWebsitePageViewSet"),
    basename="public-website-page",
)
router.register(
    "sections", _public(PageSectionViewSet, "PublicPageSectionViewSet"),
    basename="public-page-section",
)
router.register(
    "services", _public(ServiceViewSet, "PublicServiceViewSet"),
    basename="public-service",
)
router.register(
    "products", _public(ProductViewSet, "PublicProductViewSet"),
    basename="public-product",
)
router.register(
    "browser-plans", _public(BrowserPlanViewSet, "PublicBrowserPlanViewSet"),
    basename="public-browser-plan",
)
router.register(
    "app-downloads", _public(AppDownloadViewSet, "PublicAppDownloadViewSet"),
    basename="public-app-download",
)
router.register(
    "media", _public(MediaItemViewSet, "PublicMediaItemViewSet"),
    basename="public-media",
)
router.register(
    "portfolio", _public(PortfolioProjectViewSet, "PublicPortfolioProjectViewSet"),
    basename="public-portfolio",
)
router.register(
    "events", _public(EventViewSet, "PublicEventViewSet"),
    basename="public-event",
)
router.register(
    "tutorials", _public(TutorialViewSet, "PublicTutorialViewSet"),
    basename="public-tutorial",
)
router.register(
    "faqs", _public(FAQViewSet, "PublicFAQViewSet"),
    basename="public-faq",
)
router.register(
    "offices", _public(OfficeViewSet, "PublicOfficeViewSet"),
    basename="public-office",
)
router.register(
    "technologies", _public(TechnologyViewSet, "PublicTechnologyViewSet"),
    basename="public-technology",
)
router.register(
    "integrations", _public(IntegrationViewSet, "PublicIntegrationViewSet"),
    basename="public-integration",
)

urlpatterns = router.urls
