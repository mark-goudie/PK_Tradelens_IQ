from rest_framework import viewsets, permissions, generics, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.models import User
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.core.cache import cache
import hashlib

from .models import (
    TariffUpdate, FTAAgreement, BunkerPrice,
    MarketStatistic, Alert, UserProfile
)
from .serializers import (
    TariffUpdateSerializer, FTAAgreementSerializer, BunkerPriceSerializer,
    MarketStatisticSerializer, AlertSerializer, UserProfileSerializer,
    UserRegistrationSerializer, UserSerializer
)


@method_decorator(cache_page(60 * 15), name='list')  # Cache for 15 minutes
class TariffUpdateViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TariffUpdate.objects.all()
    serializer_class = TariffUpdateSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['country', 'date', 'product']
    search_fields = ['country', 'product']
    ordering_fields = ['date', 'new_rate']


class FTAAgreementViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FTAAgreement.objects.all()
    serializer_class = FTAAgreementSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['start_date']
    search_fields = ['name', 'summary']
    ordering_fields = ['start_date']


class BunkerPriceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BunkerPrice.objects.all()
    serializer_class = BunkerPriceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['port', 'date', 'fuel_type']
    search_fields = ['port']
    ordering_fields = ['date', 'price_per_ton']
    
    @action(detail=False, methods=['get'])
    def latest_prices(self, request):
        port = request.query_params.get('port', None)
        cache_key = f"latest_bunker_prices_{hashlib.md5(str(port).encode()).hexdigest()}"
        
        # Try to get from cache first
        cached_data = cache.get(cache_key)
        if cached_data is not None:
            return Response(cached_data)
        
        if port:
            # Use subquery to get latest date for each fuel type at a specific port
            from django.db.models import OuterRef, Subquery
            latest_dates = BunkerPrice.objects.filter(
                port=port,
                fuel_type=OuterRef('fuel_type')
            ).order_by('-date').values('date')[:1]
            
            latest = self.queryset.filter(
                port=port,
                date__in=Subquery(latest_dates)
            ).select_related().order_by('fuel_type')
        else:
            # For all ports, get latest price for each port-fuel combination
            from django.db.models import OuterRef, Subquery
            latest_dates = BunkerPrice.objects.filter(
                port=OuterRef('port'),
                fuel_type=OuterRef('fuel_type')
            ).order_by('-date').values('date')[:1]
            
            latest = self.queryset.filter(
                date__in=Subquery(latest_dates)
            ).select_related().order_by('port', 'fuel_type')
        
        serializer = self.get_serializer(latest, many=True)
        response_data = serializer.data
        
        # Cache for 30 minutes
        cache.set(cache_key, response_data, 60 * 30)
        return Response(response_data)


class MarketStatisticViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MarketStatistic.objects.all()
    serializer_class = MarketStatisticSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['country', 'commodity', 'date']
    search_fields = ['country', 'commodity']
    ordering_fields = ['date', 'value', 'volume']


class AlertViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['type', 'region_tag', 'effective_date']
    search_fields = ['title', 'summary', 'region_tag']
    ordering_fields = ['effective_date', 'created_at']
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        recent_alerts = self.queryset[:10]
        serializer = self.get_serializer(recent_alerts, many=True)
        return Response(serializer.data)


class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]


class UserProfileView(generics.RetrieveUpdateAPIView):
    queryset = UserProfile.objects.select_related('user')
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user.userprofile


class CustomTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        if response.status_code == 200:
            # Use select_related to avoid N+1 query
            try:
                user = User.objects.select_related('userprofile').get(
                    username=request.data['username']
                )
                response.data['user'] = UserSerializer(user).data
                if hasattr(user, 'userprofile'):
                    response.data['organisation'] = user.userprofile.organisation
                    response.data['role'] = user.userprofile.role
            except User.DoesNotExist:
                pass
        return response
