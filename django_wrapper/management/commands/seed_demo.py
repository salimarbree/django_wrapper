from django.core.management.base import BaseCommand

from browserPlan.models import BrowserPlan
from menuItem.models import NavigationItem
from office.models import Office
from pageSection.models import PageSection
from product.models import Product
from service.models import Service
from siteSetting.models import SiteSetting
from websitePage.models import WebsitePage

PAGES = [
    ("Homepage", "home", "/", "Zay Global Solutions — Software and engineering services."),
    ("Company profile", "about", "/about/", "Learn about Zay Global Solutions."),
    ("Services", "services", "/services/", "Software and engineering service catalog."),
    ("Engineering expertise", "expertise", "/expertise/", "Explore engineering disciplines."),
    ("Portfolio", "portfolio", "/portfolio/", "Projects and case studies."),
    ("Products", "products", "/products/", "Product information, pricing and availability."),
    ("Zentra Browser", "zentra-browser", "/browser/", "A personal on-device browser."),
]

HOME_SECTIONS = [
    ("Hero banner", "hero", "Software built for your business.",
     "From web and mobile applications to secure infrastructure, payment systems and connected "
     "services, we build software around real business needs.",
     "SOFTWARE & TECHNOLOGY", "Explore services",
     ["Security-minded design", "Built for the long term"]),
    ("Company introduction", "company_intro", "Software, designed around people.", "", "", "", []),
    ("Software & engineering services", "services", "Software & engineering services", "", "", "", []),
    ("Portfolio showcase", "portfolio", "Explore our portfolio", "", "", "", []),
    ("Products & pricing", "products", "Products & pricing", "", "", "", []),
    ("Security & scalability", "security", "Security & scalability", "", "", "", []),
    ("Third-party integrations", "integrations", "Connect apps, AI and payment systems", "", "", "", []),
    ("Technology stack", "technology_stack", "Languages, frameworks & tools", "", "", "", []),
    ("Engineering principles", "principles", "Our engineering principles", "", "", "", []),
    ("Delivery process", "delivery_process", "How we deliver", "", "", "", []),
    ("Company life & events", "company_life", "Life at Zay Global Solutions", "", "", "", []),
    ("Tutorials & learning", "tutorials", "Tutorials & learning", "", "", "", []),
    ("Frequently asked questions", "faq", "Frequently asked questions", "", "", "", []),
    ("Final call to action", "final_cta", "Let’s build the right solution.", "", "", "", []),
]

NAVIGATION = [
    ("Solutions", "Main navigation", "/expertise/"),
    ("Web applications", "Solutions / Software development", "/expertise/software-engineering/"),
    ("Mobile applications", "Solutions / Software development", "/expertise/software-engineering/"),
    ("Desktop applications", "Solutions / Software development", "/expertise/software-engineering/"),
    ("Business software", "Solutions / Software development", "/expertise/software-engineering/"),
    ("API engineering", "Solutions / Software development", "/expertise/software-engineering/"),
    ("UI / UX design", "Solutions / Design & product", "/expertise/product-design/"),
]

PRODUCTS = [
    {
        "title": "Zentra Browser", "slug": "zentra-browser", "category": "Private browser",
        "short_description": "A personal on-device browser.",
        "pricing_model": "starting_from", "amount": "5.00", "currency": "USD",
        "billing_interval": "monthly", "display_availability": "enabled", "sort_order": 1,
    },
    {
        "title": "Business workspace", "slug": "business-workspace", "category": "Business platform",
        "short_description": "Illustrative business workspace dashboard",
        "pricing_model": "fixed", "amount": "49.00", "currency": "USD",
        "billing_interval": "monthly", "display_availability": "demo_content", "sort_order": 2,
    },
    {
        "title": "Custom digital platform", "slug": "custom-digital-platform",
        "category": "Tailored software",
        "short_description": "Illustrative cross-platform digital service",
        "pricing_model": "by_discussion", "amount": None, "currency": "USD",
        "billing_interval": "", "pricing_note": "By discussion",
        "display_availability": "demo_content", "sort_order": 3,
    },
]

PLANS = [
    {
        "title": "Proxy", "slug": "proxy",
        "short_description": "A private connection for everyday browsing.",
        "amount": "5.00", "currency": "USD", "billing_interval": "monthly",
        "items": [
            "Zentra browser access",
            "Authenticated Zentra proxy",
            "Direct and proxy connection modes",
            "Saved sites and per-site zoom",
            "Android and available desktop downloads",
        ],
        "display_availability": "proposed", "is_featured": True,
        "is_enabled": True, "is_visible": True, "sort_order": 1,
    },
]

SERVICE = {
    "title": "Software engineering",
    "category": "Engineering capability",
    "short_description": (
        "Purpose-built web, mobile and business software, with clear interfaces and "
        "maintainable foundations."
    ),
    "detailed_description": (
        "Choose the architecture and development approach around the real needs of the product, "
        "its users and its operating environment."
    ),
    "items": [
        "Web applications — Responsive web experiences, customer portals and web-based business applications.",
        "Mobile applications — Mobile experiences for supported devices, with considered native or cross-platform architecture.",
        "Desktop applications — Build desktop software for Windows, macOS and Linux, with native or cross-platform delivery.",
        "Business software — Software designed around business processes, operations and information workflows.",
        "API engineering — Clearly defined application interfaces and reusable backend components.",
    ],
    "display_availability": "information_only",
    "icon_name": "code",
    "url_slug": "software-engineering",
    "link_url": "/expertise/software-engineering/",
}

OFFICES = [
    {
        "name": "Bangladesh office", "location": "Dhaka, Bangladesh",
        "phone": "+8801916009922", "email": "zayco2u@gmail.com", "sort_order": 1,
    },
    {
        "name": "Cambodia office", "location": "Phnom Penh, Cambodia",
        "phone": "+85581243000", "email": "zayco2u@gmail.com", "sort_order": 2,
    },
]

SETTINGS = [
    ("brand", "brand", "Brand", {
        "name": "Zay Global Solutions", "short_name": "ZGS",
        "admin_title": "ZGS Administration",
    }),
    ("company_profile", "company_profile", "Company profile", {
        "name": "Zay Global Solutions",
        "description": "Software, designed around people.",
        "email": "zayco2u@gmail.com",
    }),
]


class Command(BaseCommand):
    help = "Seed demo website content that matches the administration screens."

    def handle(self, *args, **options):
        home = None
        for order, (title, slug, url, description) in enumerate(PAGES, start=1):
            page, _ = WebsitePage.objects.update_or_create(
                slug=slug,
                defaults={
                    "title": title, "url": url, "description": description,
                    "is_visible": True, "sort_order": order,
                },
            )
            if slug == "home":
                home = page

        for order, (name, section_type, heading, description, small_heading,
                    button_text, items) in enumerate(HOME_SECTIONS, start=1):
            PageSection.objects.update_or_create(
                page=home, section_type=section_type,
                defaults={
                    "name": name, "heading": heading, "description": description,
                    "small_heading": small_heading, "button_text": button_text,
                    "list_items": items, "is_visible": True, "sort_order": order,
                },
            )

        for order, (title, group, url) in enumerate(NAVIGATION, start=1):
            NavigationItem.objects.update_or_create(
                title=title, location="desktop_header",
                defaults={"group": group, "url": url, "is_visible": True, "sort_order": order},
            )

        for data in PRODUCTS:
            Product.objects.update_or_create(slug=data["slug"], defaults=data)

        for data in PLANS:
            BrowserPlan.objects.update_or_create(slug=data["slug"], defaults=data)

        Service.objects.update_or_create(
            url_slug=SERVICE["url_slug"],
            defaults={**SERVICE, "is_visible": True, "sort_order": 1},
        )

        for data in OFFICES:
            Office.objects.update_or_create(
                name=data["name"], defaults={**data, "is_visible": True},
            )

        for key, group, label, value in SETTINGS:
            SiteSetting.objects.update_or_create(
                key=key, defaults={"group": group, "label": label, "value": value, "is_visible": True},
            )

        self.stdout.write(self.style.SUCCESS("Demo website content seeded."))
