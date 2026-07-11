from rest_framework import serializers
from .models import Device, DeviceStatus

class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = ['id', 'device_model', 'manufacturer', 'android_version', 'android_id', 'registered_at', 'last_seen', 'is_active']
        read_only_fields = ['id', 'registered_at', 'last_seen', 'is_active']

class DeviceStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeviceStatus
        fields = ['id', 'device', 'battery_percentage', 'is_charging', 'network_type', 'is_gps_enabled', 'storage_total', 'storage_used', 'ram_total', 'ram_used', 'timestamp']
        read_only_fields = ['id', 'device', 'timestamp']
