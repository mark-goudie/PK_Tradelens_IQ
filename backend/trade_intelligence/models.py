from django.db import models
from django.contrib.auth.models import User


class TariffUpdate(models.Model):
    date = models.DateField(db_index=True)
    country = models.CharField(max_length=100, db_index=True)
    product = models.CharField(max_length=200, db_index=True)
    new_rate = models.DecimalField(max_digits=10, decimal_places=2)
    source_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']
        indexes = [
            models.Index(fields=['country', 'date']),
            models.Index(fields=['country', 'product']),
            models.Index(fields=['date', 'country', 'product']),
        ]

    def __str__(self):
        return f"{self.country} - {self.product} ({self.date})"


class FTAAgreement(models.Model):
    name = models.CharField(max_length=200, db_index=True)
    countries_involved = models.JSONField()
    start_date = models.DateField(db_index=True)
    summary = models.TextField()
    document_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']
        indexes = [
            models.Index(fields=['start_date', 'name']),
        ]

    def __str__(self):
        return self.name


class BunkerPrice(models.Model):
    FUEL_TYPE_CHOICES = [
        ('IFO380', 'IFO 380'),
        ('VLSFO', 'Very Low Sulphur Fuel Oil'),
        ('MGO', 'Marine Gas Oil'),
        ('HSFO', 'High Sulphur Fuel Oil'),
    ]

    port = models.CharField(max_length=100, db_index=True)
    date = models.DateField(db_index=True)
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPE_CHOICES, db_index=True)
    price_per_ton = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']
        unique_together = ['port', 'date', 'fuel_type']
        indexes = [
            models.Index(fields=['port', 'fuel_type', 'date']),
            models.Index(fields=['date', 'price_per_ton']),
        ]

    def __str__(self):
        return f"{self.port} - {self.fuel_type} - ${self.price_per_ton} ({self.date})"


class MarketStatistic(models.Model):
    country = models.CharField(max_length=100, db_index=True)
    commodity = models.CharField(max_length=200, db_index=True)
    date = models.DateField(db_index=True)
    value = models.DecimalField(max_digits=15, decimal_places=2)
    volume = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    source_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']
        indexes = [
            models.Index(fields=['country', 'commodity', 'date']),
            models.Index(fields=['commodity', 'date']),
            models.Index(fields=['date', 'value']),
        ]

    def __str__(self):
        return f"{self.country} - {self.commodity} ({self.date})"


class Alert(models.Model):
    ALERT_TYPE_CHOICES = [
        ('tariff', 'Tariff Change'),
        ('fta', 'FTA Update'),
        ('bunker', 'Bunker Price Alert'),
        ('market', 'Market Update'),
        ('regulatory', 'Regulatory Change'),
    ]

    type = models.CharField(max_length=20, choices=ALERT_TYPE_CHOICES, db_index=True)
    title = models.CharField(max_length=200)
    summary = models.TextField()
    region_tag = models.CharField(max_length=100, db_index=True)
    effective_date = models.DateField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-effective_date', '-created_at']
        indexes = [
            models.Index(fields=['type', 'effective_date']),
            models.Index(fields=['region_tag', 'effective_date']),
            models.Index(fields=['effective_date', 'created_at']),
        ]

    def __str__(self):
        return f"{self.type.upper()} - {self.title}"


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('admin', 'Admin'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    organisation = models.CharField(max_length=200)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.organisation}"
