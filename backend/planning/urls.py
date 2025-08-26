from rest_framework import routers
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import DisponibiliteViewSet, me

router = routers.DefaultRouter()
router.register('disponibilites', DisponibiliteViewSet, basename='disponibilite')

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', me, name='me'),
    path('', include(router.urls)),
]
