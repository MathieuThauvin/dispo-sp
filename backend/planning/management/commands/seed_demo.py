from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth import get_user_model
from planning.models import (
    Competence,
    UserCompetence,
    Periode,
    ConfigPeriode,
    BesoinsCreneau,
    Disponibilite,
)
from datetime import timedelta
import random

User = get_user_model()


class Command(BaseCommand):
    help = "Crée des données de démonstration"

    def handle(self, *args, **options):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@demo.fr', 'Admin!2345')
        # compétences
        codes = ['FPT_CA', 'FPT_CD', 'VSAV_CA', 'INF', 'CONDUCTEUR_PL', 'SP']
        comps = {}
        for code in codes:
            comps[code], _ = Competence.objects.get_or_create(code=code, libelle=code)
        # volontaires
        for i in range(1, 11):
            u, _ = User.objects.get_or_create(username=f'vol{i}', defaults={'email': f'vol{i}@demo.fr', 'password': 'Volontaire!2345'})
            u.set_password('Volontaire!2345')
            u.save()
            UserCompetence.objects.get_or_create(user=u, competence=comps['SP'])
        # période
        today = timezone.now().date()
        next_month = (today.replace(day=1) + timedelta(days=32)).replace(day=1)
        periode, _ = Periode.objects.get_or_create(annee=next_month.year, mois=next_month.month, defaults={'date_limite_dispos': next_month - timedelta(days=10)})
        ConfigPeriode.objects.get_or_create(periode=periode)
        for t in ['NUIT_SEMAINE', 'JOUR_WE', 'NUIT_WE', 'JOUR24_WE']:
            BesoinsCreneau.objects.get_or_create(periode=periode, type=t, requis_par_competence={'SP': 1})
        # dispos aléatoires
        for user in User.objects.filter(role='VOL'):
            for j in range(5):
                d = next_month + timedelta(days=random.randint(0,27))
                Disponibilite.objects.get_or_create(user=user, periode=periode, date=d, type=random.choice(['NUIT_SEMAINE', 'JOUR_WE', 'NUIT_WE']))
        self.stdout.write(self.style.SUCCESS('Données de démonstration créées'))
