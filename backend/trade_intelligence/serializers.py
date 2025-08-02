from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    TariffUpdate, FTAAgreement, BunkerPrice,
    MarketStatistic, Alert, UserProfile
)


class TariffUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TariffUpdate
        fields = ['id', 'date', 'country', 'product', 'new_rate', 'source_url', 'created_at']
        read_only_fields = ['created_at', 'updated_at']
        
    def to_representation(self, instance):
        # Optimize serialization by avoiding unnecessary field lookups
        return {
            'id': instance.id,
            'date': instance.date,
            'country': instance.country,
            'product': instance.product,
            'new_rate': str(instance.new_rate),
            'source_url': instance.source_url,
            'created_at': instance.created_at,
        }


class FTAAgreementSerializer(serializers.ModelSerializer):
    class Meta:
        model = FTAAgreement
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class BunkerPriceSerializer(serializers.ModelSerializer):
    fuel_type_display = serializers.CharField(source='get_fuel_type_display', read_only=True)
    
    class Meta:
        model = BunkerPrice
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class MarketStatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = MarketStatistic
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class AlertSerializer(serializers.ModelSerializer):
    type_display = serializers.CharField(source='get_type_display', read_only=True)
    
    class Meta:
        model = Alert
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    organisation = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'organisation']
    
    def create(self, validated_data):
        organisation = validated_data.pop('organisation')
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        UserProfile.objects.create(user=user, organisation=organisation)
        return user