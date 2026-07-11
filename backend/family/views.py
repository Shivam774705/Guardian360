from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Family, FamilyMember, FamilyInvite
from .serializers import FamilySerializer, FamilyMemberSerializer, FamilyInviteSerializer, InviteMemberSerializer
from drf_spectacular.utils import extend_schema
from django.utils.timezone import now
from datetime import timedelta
import uuid

class FamilyViewSet(viewsets.ModelViewSet):
    serializer_class = FamilySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Users can only see families they are members of
        return Family.objects.filter(members__user=self.request.user)

    def perform_create(self, serializer):
        family = serializer.save(created_by=self.request.user)
        # Add creator as Admin member automatically
        FamilyMember.objects.create(
            family=family,
            user=self.request.user,
            role='Admin'
        )

    @action(detail=True, methods=['get'])
    def members(self, request, pk=None):
        family = self.get_object()
        members = FamilyMember.objects.filter(family=family)
        serializer = FamilyMemberSerializer(members, many=True)
        return Response(serializer.data)

    @extend_schema(request=InviteMemberSerializer, responses=FamilyInviteSerializer)
    @action(detail=True, methods=['post'])
    def invite(self, request, pk=None):
        family = self.get_object()
        
        # Check if user is Admin
        if not FamilyMember.objects.filter(family=family, user=request.user, role='Admin').exists():
            return Response({'error': 'Only Admins can invite members.'}, status=status.HTTP_403_FORBIDDEN)
            
        serializer = InviteMemberSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
        email = serializer.validated_data['email']
        
        # Prevent inviting users who are already family members
        if FamilyMember.objects.filter(family=family, user__email=email).exists():
            return Response({'error': 'User is already a family member.'}, status=status.HTTP_400_BAD_REQUEST)
            
        # Prevent duplicate pending invites
        if FamilyInvite.objects.filter(family=family, email=email, status='Pending').exists():
            return Response({'error': 'A pending invite already exists for this email.'}, status=status.HTTP_400_BAD_REQUEST)
            
        invite = FamilyInvite.objects.create(
            family=family,
            invited_by=request.user,
            email=email,
            token=str(uuid.uuid4()),
            expires_at=now() + timedelta(days=7)
        )
        
        response_serializer = FamilyInviteSerializer(invite)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)
