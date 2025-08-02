from celery import shared_task
from django.core.cache import cache
from django.db import transaction
from django.utils import timezone
import logging
from datetime import timedelta

logger = logging.getLogger(__name__)

@shared_task(bind=True, retry_kwargs={'max_retries': 3, 'countdown': 60})
def update_tariff_data(self):
    """
    Background task to update tariff data from external sources.
    This should be run periodically (e.g., daily).
    """
    try:
        # Clear related caches
        cache.delete_many([
            'latest_tariff_updates',
            'tariff_countries',
        ])
        
        # Your data update logic here
        logger.info("Tariff data update completed successfully")
        return {"status": "success", "message": "Tariff data updated"}
        
    except Exception as exc:
        logger.error(f"Error updating tariff data: {exc}")
        raise self.retry(exc=exc)

@shared_task(bind=True, retry_kwargs={'max_retries': 3, 'countdown': 60})
def update_bunker_prices(self):
    """
    Background task to update bunker prices from external sources.
    """
    try:
        # Clear bunker price caches
        cache_keys = cache.keys("latest_bunker_prices_*")
        if cache_keys:
            cache.delete_many(cache_keys)
        
        # Your bunker price update logic here
        logger.info("Bunker price data update completed successfully")
        return {"status": "success", "message": "Bunker prices updated"}
        
    except Exception as exc:
        logger.error(f"Error updating bunker prices: {exc}")
        raise self.retry(exc=exc)

@shared_task(bind=True, retry_kwargs={'max_retries': 2, 'countdown': 30})
def generate_alert_notifications(self):
    """
    Generate and send alert notifications based on data changes.
    """
    try:
        from .models import Alert
        
        # Get recent alerts that need notification
        recent_alerts = Alert.objects.filter(
            created_at__gte=timezone.now() - timedelta(hours=1)
        )
        
        # Process notifications
        notifications_sent = 0
        for alert in recent_alerts:
            # Your notification logic here (email, SMS, etc.)
            notifications_sent += 1
        
        logger.info(f"Sent {notifications_sent} alert notifications")
        return {"status": "success", "notifications_sent": notifications_sent}
        
    except Exception as exc:
        logger.error(f"Error generating alert notifications: {exc}")
        raise self.retry(exc=exc)

@shared_task
def cleanup_old_data():
    """
    Clean up old data to maintain database performance.
    Run this task weekly.
    """
    try:
        from .models import Alert
        
        # Delete alerts older than 1 year
        cutoff_date = timezone.now() - timedelta(days=365)
        deleted_alerts = Alert.objects.filter(created_at__lt=cutoff_date).delete()
        
        # Clear old cache entries
        cache.clear()
        
        logger.info(f"Cleanup completed. Deleted {deleted_alerts[0]} old alerts")
        return {"status": "success", "deleted_alerts": deleted_alerts[0]}
        
    except Exception as exc:
        logger.error(f"Error during cleanup: {exc}")
        return {"status": "error", "message": str(exc)}

@shared_task(bind=True)
def bulk_data_import(self, data_type, file_path):
    """
    Optimized bulk data import task with chunked processing.
    """
    try:
        chunk_size = 1000
        total_processed = 0
        
        # Use transaction for better performance
        with transaction.atomic():
            # Your bulk import logic here
            # Process data in chunks to avoid memory issues
            pass
        
        # Clear relevant caches after import
        cache.delete_many([
            f'{data_type}_list',
            f'latest_{data_type}',
        ])
        
        logger.info(f"Bulk import completed: {total_processed} records processed")
        return {"status": "success", "records_processed": total_processed}
        
    except Exception as exc:
        logger.error(f"Error in bulk import: {exc}")
        raise self.retry(exc=exc)