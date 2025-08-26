from django.contrib import admin
from .models import (
    User,
    Competence,
    UserCompetence,
    Periode,
    ConfigPeriode,
    BesoinsCreneau,
    Disponibilite,
    Planning,
    Affectation,
    Alerte,
)

admin.site.register(User)
admin.site.register(Competence)
admin.site.register(UserCompetence)
admin.site.register(Periode)
admin.site.register(ConfigPeriode)
admin.site.register(BesoinsCreneau)
admin.site.register(Disponibilite)
admin.site.register(Planning)
admin.site.register(Affectation)
admin.site.register(Alerte)
