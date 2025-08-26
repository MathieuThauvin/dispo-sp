from rest_framework import serializers
from .models import Disponibilite, Periode, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']


class DisponibiliteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disponibilite
        fields = ['id', 'date', 'type']


class PeriodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Periode
        fields = ['id', 'annee', 'mois', 'statut', 'date_limite_dispos']
