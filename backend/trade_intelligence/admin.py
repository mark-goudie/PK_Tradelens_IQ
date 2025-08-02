from django.contrib import admin
from .models import (
    TariffUpdate, FTAAgreement, BunkerPrice,
    MarketStatistic, Alert, UserProfile
)


@admin.register(TariffUpdate)
class TariffUpdateAdmin(admin.ModelAdmin):
    list_display = ['country', 'product', 'new_rate', 'date', 'created_at']
    list_filter = ['country', 'date']
    search_fields = ['country', 'product']
    ordering = ['-date']


@admin.register(FTAAgreement)
class FTAAgreementAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_date', 'created_at']
    list_filter = ['start_date']
    search_fields = ['name', 'summary']
    ordering = ['-start_date']


@admin.register(BunkerPrice)
class BunkerPriceAdmin(admin.ModelAdmin):
    list_display = ['port', 'fuel_type', 'price_per_ton', 'date', 'created_at']
    list_filter = ['port', 'fuel_type', 'date']
    search_fields = ['port']
    ordering = ['-date']


@admin.register(MarketStatistic)
class MarketStatisticAdmin(admin.ModelAdmin):
    list_display = ['country', 'commodity', 'value', 'volume', 'date', 'created_at']
    list_filter = ['country', 'date']
    search_fields = ['country', 'commodity']
    ordering = ['-date']


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['type', 'title', 'region_tag', 'effective_date', 'created_at']
    list_filter = ['type', 'region_tag', 'effective_date']
    search_fields = ['title', 'summary']
    ordering = ['-effective_date']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'organisation', 'role', 'created_at']
    list_filter = ['role']
    search_fields = ['user__username', 'organisation']
