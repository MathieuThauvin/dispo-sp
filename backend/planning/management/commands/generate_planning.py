from django.core.management.base import BaseCommand, CommandError
from planning.models import Periode
from planning.algorithm import generer_planning


class Command(BaseCommand):
    help = 'Génère un planning pour une période donnée'

    def add_arguments(self, parser):
        parser.add_argument('periode_id', type=int)

    def handle(self, *args, **options):
        try:
            periode = Periode.objects.get(id=options['periode_id'])
        except Periode.DoesNotExist:
            raise CommandError('Période introuvable')
        planning = generer_planning(periode)
        self.stdout.write(self.style.SUCCESS(f'Planning {planning.id} généré'))
