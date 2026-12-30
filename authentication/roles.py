"""Role groups and permission helpers for content models."""

from django.contrib.auth.models import ContentType, Group, Permission

ROLES = ("viewer", "editor", "admin")
ROLE_PERMISSIONS = {
    "viewer": ("view",),
    "editor": ("view", "add", "change", "delete"),
    "admin": ("view", "add", "change", "delete"),
}

CONTENT_MODELS = [
    ("menuItem", "navigationitem"),
    ("websitePage", "websitepage"),
    ("pageSection", "pagesection"),
    ("service", "service"),
    ("product", "product"),
    ("browserPlan", "browserplan"),
    ("appDownload", "appdownload"),
    ("mediaItem", "mediaitem"),
    ("portfolioProject", "portfolioproject"),
    ("event", "event"),
    ("tutorial", "tutorial"),
    ("faq", "faq"),
    ("office", "office"),
    ("technology", "technology"),
    ("integration", "integration"),
    ("siteSetting", "sitesetting"),
]


def user_role(user):
    """Return the highest role group name of a user, or None."""
    if user is None or not user.is_authenticated:
        return None
    if user.is_superuser:
        return "admin"
    names = {group.name for group in user.groups.all()}
    for role in ("admin", "editor", "viewer"):
        if role in names:
            return role
    return None


def assign_role(user, role):
    """Set exactly one role group on a user. Keeps other non-role groups."""
    if role not in ROLES:
        raise ValueError(f"Unknown role: {role}")
    if user.is_superuser:
        return
    group, _ = Group.objects.get_or_create(name=role)
    other_groups = [g for g in user.groups.all() if g.name not in ROLES]
    user.groups.set(other_groups + [group])


def sync_roles():
    """Create role groups and give them model permissions. Safe to run again."""
    for role, kinds in ROLE_PERMISSIONS.items():
        group, _ = Group.objects.get_or_create(name=role)
        perms = []
        for app_label, model_name in CONTENT_MODELS:
            content_type, _ = ContentType.objects.get_or_create(
                app_label=app_label, model=model_name
            )
            for kind in kinds:
                perm, _ = Permission.objects.get_or_create(
                    codename=f"{kind}_{model_name}",
                    content_type=content_type,
                    defaults={"name": f"Can {kind} {model_name}"},
                )
                perms.append(perm)
        group.permissions.add(*perms)
