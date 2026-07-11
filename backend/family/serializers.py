from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Family, FamilyMember, FamilyInvite

User = get_user_model()

class FamilyMemberSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source='user.email', read_only=True)
    first_name = serializers.CharField(source='user.first_name', read_only=True)
    last_name = serializers.CharField(source='user.last_name', read_only=True)

    class Meta:
        model = FamilyMember
        fields = ['id', 'user_email', 'first_name', 'last_name', 'role', 'joined_at']

class FamilySerializer(serializers.ModelSerializer):
    members = FamilyMemberSerializer(many=True, read_only=True)
    created_by_email = serializers.EmailField(source='created_by.email', read_only=True)

    class Meta:
        model = Family
        fields = ['id', 'name', 'created_by_email', 'created_at', 'members']

class FamilyInviteSerializer(serializers.ModelSerializer):
    class Meta:
        model = FamilyInvite
        fields = ['id', 'family', 'email', 'status', 'created_at', 'expires_at']
        read_only_fields = ['status', 'expires_at']

class InviteMemberSerializer(serializers.Serializer):
    email = serializers.EmailField()
