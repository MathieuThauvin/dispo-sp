from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Disponibilite, Periode
from .serializers import DisponibiliteSerializer, UserSerializer


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def me(request):
    return Response(UserSerializer(request.user).data)


class DisponibiliteViewSet(viewsets.ModelViewSet):
    serializer_class = DisponibiliteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        periode = Periode.objects.order_by('-annee', '-mois').first()
        return Disponibilite.objects.filter(user=self.request.user, periode=periode)

    def perform_create(self, serializer):
        periode = Periode.objects.order_by('-annee', '-mois').first()
        serializer.save(user=self.request.user, periode=periode)
