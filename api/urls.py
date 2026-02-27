from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()
# router.register(r'staff', StaffViewSet, basename='staff')

#endpoint pour la gestion des voitures

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import TerroristeViewSet
from .views import RecognizeView

router = DefaultRouter()
router.register(r'terroristes', TerroristeViewSet, basename='terroristes')

urlpatterns = [
    path('', include(router.urls)),
    path('recognize/', RecognizeView.as_view(), name='recognize'),

]

