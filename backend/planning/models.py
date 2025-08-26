from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    class Roles(models.TextChoices):
        VOLONTAIRE = 'VOL', _('Volontaire')
        ADMIN = 'ADM', _('Administrateur')

    email = models.EmailField(_('email address'), unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=3, choices=Roles.choices, default=Roles.VOLONTAIRE)


class Competence(models.Model):
    code = models.CharField(max_length=32, unique=True)
    libelle = models.CharField(max_length=255)

    def __str__(self):
        return self.libelle


class UserCompetence(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    competence = models.ForeignKey(Competence, on_delete=models.CASCADE)
    valide_depuis = models.DateField(null=True, blank=True)
    valide_jusqua = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ('user', 'competence')


class Periode(models.Model):
    class Statut(models.TextChoices):
        EN_SAISIE = 'EN_SAISIE', _('En saisie')
        CLOTUREE = 'CLOTUREE', _('Cloturée')
        PLANIFIEE = 'PLANIFIEE', _('Planifiée')

    annee = models.PositiveIntegerField()
    mois = models.PositiveIntegerField()
    statut = models.CharField(max_length=12, choices=Statut.choices, default=Statut.EN_SAISIE)
    date_limite_dispos = models.DateField()

    class Meta:
        unique_together = ('annee', 'mois')


class ConfigPeriode(models.Model):
    periode = models.OneToOneField(Periode, on_delete=models.CASCADE)
    max_dispos_nuit_semaine = models.PositiveIntegerField(default=8)
    max_dispos_jour_we = models.PositiveIntegerField(default=6)
    max_dispos_nuit_we = models.PositiveIntegerField(default=6)
    max_dispos_24h_we = models.PositiveIntegerField(default=2)


class BesoinsCreneau(models.Model):
    class Type(models.TextChoices):
        NUIT_SEMAINE = 'NUIT_SEMAINE', _('Nuit semaine')
        JOUR_WE = 'JOUR_WE', _('Jour week-end')
        NUIT_WE = 'NUIT_WE', _('Nuit week-end')
        JOUR24_WE = 'JOUR24_WE', _('24h week-end')

    periode = models.ForeignKey(Periode, on_delete=models.CASCADE)
    type = models.CharField(max_length=12, choices=Type.choices)
    jour_semaine = models.PositiveIntegerField(null=True, blank=True)
    requis_par_competence = models.JSONField(default=dict)


class Disponibilite(models.Model):
    class Type(models.TextChoices):
        NUIT_SEMAINE = 'NUIT_SEMAINE', _('Nuit semaine')
        JOUR_WE = 'JOUR_WE', _('Jour week-end')
        NUIT_WE = 'NUIT_WE', _('Nuit week-end')
        JOUR24_WE = 'JOUR24_WE', _('24h week-end')

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    periode = models.ForeignKey(Periode, on_delete=models.CASCADE)
    date = models.DateField()
    type = models.CharField(max_length=12, choices=Type.choices)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'periode', 'date', 'type')
        indexes = [
            models.Index(fields=['periode', 'user', 'date']),
            models.Index(fields=['date', 'type']),
        ]


class Planning(models.Model):
    class Statut(models.TextChoices):
        PROPOSE = 'PROPOSE', _('Proposé')
        VALIDE = 'VALIDE', _('Validé')
        PUBLIE = 'PUBLIE', _('Publié')

    periode = models.ForeignKey(Periode, on_delete=models.CASCADE)
    genere_le = models.DateTimeField(auto_now_add=True)
    algorithme_version = models.CharField(max_length=20, default='1.0')
    statut = models.CharField(max_length=7, choices=Statut.choices, default=Statut.PROPOSE)


class Affectation(models.Model):
    planning = models.ForeignKey(Planning, on_delete=models.CASCADE)
    date = models.DateField()
    type = models.CharField(max_length=12, choices=Disponibilite.Type.choices)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    competence_assignee = models.CharField(max_length=32)

    class Meta:
        unique_together = ('planning', 'date', 'type', 'user')


class Alerte(models.Model):
    class Niveau(models.TextChoices):
        INFO = 'INFO', _('Info')
        WARN = 'WARN', _('Avertissement')
        CRIT = 'CRIT', _('Critique')

    planning = models.ForeignKey(Planning, on_delete=models.CASCADE)
    date = models.DateField()
    type = models.CharField(max_length=12, choices=Disponibilite.Type.choices)
    message = models.TextField()
    niveau = models.CharField(max_length=4, choices=Niveau.choices)
