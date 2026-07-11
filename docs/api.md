# Guardian360 API Design (Initial)

This document outlines the initial REST API endpoints for Phase 1. All protected endpoints require a valid JWT token in the `Authorization: Bearer <token>` header.

## Authentication (Accounts)

### `POST /api/auth/register/`
- **Description:** Register a new user.
- **Request Body:** `{ "email": "...", "password": "...", "first_name": "...", "last_name": "..." }`
- **Response:** `201 Created` with User details and JWT tokens.

### `POST /api/auth/login/`
- **Description:** Login and obtain JWT tokens.
- **Request Body:** `{ "email": "...", "password": "..." }`
- **Response:** `200 OK` with `{ "access": "...", "refresh": "..." }`

### `POST /api/auth/refresh/`
- **Description:** Get a new access token using a refresh token.
- **Request Body:** `{ "refresh": "..." }`
- **Response:** `200 OK` with `{ "access": "..." }`

## Family

### `POST /api/family/`
- **Description:** Create a new family group.
- **Request Body:** `{ "name": "..." }`
- **Response:** `201 Created` with Family details.

### `GET /api/family/`
- **Description:** List all family groups the user belongs to.
- **Response:** `200 OK` with list of Families.

### `GET /api/family/{id}/members/`
- **Description:** List members of a specific family.
- **Response:** `200 OK` with list of FamilyMembers.

### `POST /api/family/{id}/invite/`
- **Description:** Invite a new member to the family.
- **Request Body:** `{ "email": "..." }`
- **Response:** `201 Created` with FamilyInvite details.

## Devices

### `POST /api/devices/`
- **Description:** Register a new device for the authenticated user.
- **Request Body:** `{ "device_model": "...", "manufacturer": "...", "android_version": "...", "android_id": "..." }`
- **Response:** `201 Created` with Device details.

### `GET /api/devices/`
- **Description:** List all devices registered by the user.
- **Response:** `200 OK` with list of Devices.

### `POST /api/devices/{id}/status/`
- **Description:** Upload the current status (battery, network, etc.) of a device.
- **Request Body:** `{ "battery_percentage": 85, "is_charging": true, "network_type": "Wi-Fi", "is_gps_enabled": true, ... }`
- **Response:** `201 Created`
