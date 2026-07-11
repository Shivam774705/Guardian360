import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def test_user():
    return User.objects.create_user(email='test@example.com', password='password123', first_name='Test')

@pytest.mark.django_db
def test_user_registration(api_client):
    url = reverse('auth_register')
    data = {
        'email': 'newuser@example.com',
        'password': 'password123',
        'first_name': 'New'
    }
    response = api_client.post(url, data)
    assert response.status_code == 201
    assert User.objects.filter(email='newuser@example.com').exists()

@pytest.mark.django_db
def test_user_login(api_client, test_user):
    url = reverse('token_obtain_pair')
    data = {
        'email': 'test@example.com',
        'password': 'password123'
    }
    response = api_client.post(url, data)
    assert response.status_code == 200
    assert 'access' in response.data

@pytest.mark.django_db
def test_family_creation(api_client, test_user):
    url = reverse('token_obtain_pair')
    token = api_client.post(url, {'email': 'test@example.com', 'password': 'password123'}).data['access']
    api_client.credentials(HTTP_AUTHORIZATION='Bearer ' + token)
    
    url = reverse('family-list')
    data = {'name': 'Smith Family'}
    response = api_client.post(url, data)
    assert response.status_code == 201
    assert response.data['name'] == 'Smith Family'
    
    # Check if admin member is created automatically
    assert len(response.data['members']) == 1
    assert response.data['members'][0]['role'] == 'Admin'

@pytest.mark.django_db
def test_device_registration(api_client, test_user):
    url = reverse('token_obtain_pair')
    token = api_client.post(url, {'email': 'test@example.com', 'password': 'password123'}).data['access']
    api_client.credentials(HTTP_AUTHORIZATION='Bearer ' + token)
    
    url = reverse('device-list')
    data = {
        'device_model': 'Pixel 8',
        'manufacturer': 'Google',
        'android_version': '14',
        'android_id': 'abc123xyz'
    }
    response = api_client.post(url, data)
    assert response.status_code == 201
    assert response.data['device_model'] == 'Pixel 8'
