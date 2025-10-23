"""
django command to wait to db to be available
"""

import time

from psycopg2 import OperationalError as Psycopg20Error
from django.db.utils import OperationalError
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    """django command to wait to db to be available"""

    def handle(self, *args, **options):
        """Entrypoint for command"""

        self.stdout.write("Waiting for db to be available...")
        db_up = False
        while not db_up is False:
            try:
                self.check(databases=['default'])
                db_up = True
            except (OperationalError, Psycopg20Error) :
                self.stdout.write("Waiting unavailable, waiting  1 second...")
                time.sleep(1)

        self.stdout.write(self.style.SUCCESS("Database ready !"))

