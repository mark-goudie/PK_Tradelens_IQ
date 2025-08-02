"""
Performance monitoring and optimization utilities for Trade Intelligence API.
"""

import time
import logging
from functools import wraps
from django.core.cache import cache
from django.db import connection
from django.conf import settings

logger = logging.getLogger(__name__)

def performance_monitor(func):
    """
    Decorator to monitor API endpoint performance.
    Logs execution time and database query count.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        initial_queries = len(connection.queries)
        
        try:
            result = func(*args, **kwargs)
            execution_time = time.time() - start_time
            query_count = len(connection.queries) - initial_queries
            
            logger.info(
                f"Performance: {func.__name__} - "
                f"Time: {execution_time:.3f}s, "
                f"Queries: {query_count}"
            )
            
            # Alert if performance is poor
            if execution_time > 2.0:
                logger.warning(
                    f"Slow endpoint detected: {func.__name__} took {execution_time:.3f}s"
                )
            
            if query_count > 10:
                logger.warning(
                    f"High query count: {func.__name__} executed {query_count} queries"
                )
            
            return result
            
        except Exception as e:
            execution_time = time.time() - start_time
            logger.error(
                f"Error in {func.__name__} after {execution_time:.3f}s: {str(e)}"
            )
            raise
    
    return wrapper

class CacheKeyGenerator:
    """
    Utility class for generating consistent cache keys.
    """
    
    @staticmethod
    def get_list_cache_key(model_name, filters=None, ordering=None, page=None):
        """Generate cache key for list views."""
        key_parts = [f"{model_name}_list"]
        
        if filters:
            filter_str = "_".join([f"{k}:{v}" for k, v in sorted(filters.items())])
            key_parts.append(filter_str)
        
        if ordering:
            key_parts.append(f"order:{ordering}")
        
        if page:
            key_parts.append(f"page:{page}")
        
        return "_".join(key_parts)
    
    @staticmethod
    def get_detail_cache_key(model_name, object_id):
        """Generate cache key for detail views."""
        return f"{model_name}_detail_{object_id}"

def bulk_create_optimized(model_class, objects, batch_size=1000):
    """
    Optimized bulk create function with batching.
    """
    total_created = 0
    
    for i in range(0, len(objects), batch_size):
        batch = objects[i:i + batch_size]
        model_class.objects.bulk_create(batch, ignore_conflicts=True)
        total_created += len(batch)
    
    return total_created

def get_db_performance_stats():
    """
    Get database performance statistics.
    """
    stats = {
        'total_queries': len(connection.queries),
        'queries': []
    }
    
    if settings.DEBUG:
        for query in connection.queries[-10:]:  # Last 10 queries
            stats['queries'].append({
                'sql': query['sql'][:200] + '...' if len(query['sql']) > 200 else query['sql'],
                'time': query['time']
            })
    
    return stats

class QueryOptimizer:
    """
    Utility class for common query optimizations.
    """
    
    @staticmethod
    def get_latest_by_group(model_class, group_fields, date_field='date'):
        """
        Get latest record for each group efficiently using window functions.
        For PostgreSQL only.
        """
        from django.db.models import Window, F, RowNumber
        
        return model_class.objects.annotate(
            row_number=Window(
                expression=RowNumber(),
                partition_by=group_fields,
                order_by=F(date_field).desc()
            )
        ).filter(row_number=1)
    
    @staticmethod
    def get_filtered_aggregates(model_class, filters, aggregates):
        """
        Get aggregated data with filters efficiently.
        """
        queryset = model_class.objects.filter(**filters)
        return queryset.aggregate(**aggregates)

def cache_warm_up():
    """
    Warm up cache with frequently accessed data.
    Should be run after deployments or cache clears.
    """
    from .models import TariffUpdate, BunkerPrice, Alert
    
    try:
        # Cache latest tariff updates
        latest_tariffs = TariffUpdate.objects.order_by('-date')[:100]
        cache.set('latest_tariff_updates', list(latest_tariffs.values()), 3600)
        
        # Cache latest bunker prices
        latest_bunkers = BunkerPrice.objects.order_by('-date')[:100]
        cache.set('latest_bunker_prices', list(latest_bunkers.values()), 3600)
        
        # Cache recent alerts
        recent_alerts = Alert.objects.order_by('-created_at')[:50]
        cache.set('recent_alerts', list(recent_alerts.values()), 1800)
        
        logger.info("Cache warm-up completed successfully")
        
    except Exception as e:
        logger.error(f"Cache warm-up failed: {e}")

def memory_usage_check():
    """
    Check current memory usage (requires psutil).
    """
    try:
        import psutil
        process = psutil.Process()
        memory_info = process.memory_info()
        
        return {
            'rss': memory_info.rss / 1024 / 1024,  # MB
            'vms': memory_info.vms / 1024 / 1024,  # MB
            'percent': process.memory_percent()
        }
    except ImportError:
        return {"error": "psutil not installed"}