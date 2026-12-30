from django.db import migrations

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

ROLE_PERMISSIONS = {
    "viewer": ["view"],
    "editor": ["view", "add", "change", "delete"],
    "admin": ["view", "add", "change", "delete"],
}


def create_roles(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")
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


def remove_roles(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.filter(name__in=ROLE_PERMISSIONS.keys()).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0001_initial"),
        ("contenttypes", "0001_initial"),
    ]
    operations = [
        migrations.RunPython(create_roles, remove_roles),
    ]
