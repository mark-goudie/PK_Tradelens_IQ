import os
from celery import Celery
from django.conf import settings

# Set the default Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prokinetics.settings')

app = Celery('prokinetics')

# Configure Celery using settings from Django
app.config_from_object('django.conf:settings', namespace='CELERY')

# Celery beat settings
app.conf.beat_scheduler = 'django_celery_beat.schedulers:DatabaseScheduler'

# Performance optimizations
app.conf.update(
    # Worker settings
    worker_prefetch_multiplier=1,
    task_acks_late=True,
    worker_max_tasks_per_child=1000,
    
    # Result backend settings
    result_expires=3600,  # 1 hour
    result_persistent=True,
    
    # Task routing
    task_routes={
        'trade_intelligence.tasks.data_update_*': {'queue': 'data_updates'},
        'trade_intelligence.tasks.alert_*': {'queue': 'alerts'},
        'trade_intelligence.tasks.report_*': {'queue': 'reports'},
    },
    
    # Task serialization
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    
    # Timezone
    timezone=settings.TIME_ZONE,
    enable_utc=True,
)

# Auto-discover tasks from all installed Django apps
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')