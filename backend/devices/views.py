from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Device, DeviceStatus
from .serializers import DeviceSerializer, DeviceStatusSerializer
from django.utils.timezone import now

class DeviceViewSet(viewsets.ModelViewSet):
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Device.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def status(self, request, pk=None):
        device = self.get_object()
        serializer = DeviceStatusSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(device=device)
            # Update last_seen on the device
            device.last_seen = now()
            device.save(update_fields=['last_seen'])
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
