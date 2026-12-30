from django.core.management.base import BaseCommand

from authentication.roles import sync_roles


class Command(BaseCommand):
    help = "Create the viewer, editor and admin role groups with model permissions."

    def handle(self, *args, **options):
        sync_roles()
        self.stdout.write(self.style.SUCCESS("Role groups are ready."))
