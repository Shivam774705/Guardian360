import uuid
from django.db import models
from django.conf import settings

class Device(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='devices')
    device_model = models.CharField(max_length=255)
    manufacturer = models.CharField(max_length=255)
    android_version = models.CharField(max_length=50)
    android_id = models.CharField(max_length=255, unique=True)
    registered_at = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.manufacturer} {self.device_model} ({self.user.email})"

class DeviceStatus(models.Model):
    NETWORK_CHOICES = [
        ('Wi-Fi', 'Wi-Fi'),
        ('Mobile', 'Mobile'),
        ('Offline', 'Offline'),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='statuses')
    battery_percentage = models.IntegerField(default=0)
    is_charging = models.BooleanField(default=False)
    network_type = models.CharField(max_length=50, choices=NETWORK_CHOICES, default='Offline')
    is_gps_enabled = models.BooleanField(default=False)
    storage_total = models.BigIntegerField(default=0)
    storage_used = models.BigIntegerField(default=0)
    ram_total = models.BigIntegerField(default=0)
    ram_used = models.BigIntegerField(default=0)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Status for {self.device.device_model} at {self.timestamp}"
