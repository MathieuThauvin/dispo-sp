"""Algorithme glouton simple pour assigner les volontaires aux créneaux."""
from .models import Disponibilite, Planning, Affectation, Periode

ALGO_VERSION = '1.0'


def generer_planning(periode: Periode) -> Planning:
    planning = Planning.objects.create(periode=periode, algorithme_version=ALGO_VERSION)
    # Algorithme très simplifié : pour chaque dispo on crée une affectation
    for dispo in Disponibilite.objects.filter(periode=periode):
        Affectation.objects.create(
            planning=planning,
            date=dispo.date,
            type=dispo.type,
            user=dispo.user,
            competence_assignee='SP',
        )
    return planning
