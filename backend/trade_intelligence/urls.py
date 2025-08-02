from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TariffUpdateViewSet, FTAAgreementViewSet, BunkerPriceViewSet,
    MarketStatisticViewSet, AlertViewSet, UserRegistrationView,
    UserProfileView, CustomTokenObtainPairView
)
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()
router.register(r'tariffs', TariffUpdateViewSet)
router.register(r'fta', FTAAgreementViewSet)
router.register(r'bunker', BunkerPriceViewSet)
router.register(r'market', MarketStatisticViewSet)
router.register(r'alerts', AlertViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/register/', UserRegistrationView.as_view(), name='user-registration'),
    path('auth/login/', CustomTokenObtainPairView.as_view(), name='token-obtain-pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('profile/', UserProfileView.as_view(), name='user-profile'),
]