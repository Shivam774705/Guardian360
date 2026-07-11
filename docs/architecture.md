# Guardian360 Architecture Overview

This document outlines the high-level architecture for the Guardian360 platform, intended for family safety and device tracking.

## Components

### 1. Mobile App (Android)
- **Role:** Data collection and presentation for family members.
- **Tech Stack:** Kotlin, Android Native.
- **Key Responsibilities:**
  - Background tracking of location (Live GPS).
  - Monitoring device status (Battery, Network, Storage).
  - Receiving FCM notifications.
  - Uploading offline-cached data when the network is restored.

### 2. Backend API (Django)
- **Role:** Core business logic, data validation, and aggregation.
- **Tech Stack:** Python, Django, Django REST Framework (DRF).
- **Key Responsibilities:**
  - Providing REST APIs for Mobile and Web clients.
  - JWT Authentication and session management.
  - Business logic for family groups, roles, and device ownership.
  - (Phase 8+) WebSockets via Django Channels for live updates.

### 3. Web Dashboard (React)
- **Role:** Admin interface and overview for families.
- **Tech Stack:** React 19, Vite, Material UI.
- **Key Responsibilities:**
  - Displaying live tracking on a map (React Leaflet).
  - Viewing device health metrics and analytics.
  - Managing family members and settings.

### 4. Database (MySQL / SQLite initially)
- **Role:** Persistent data storage.
- **Key Responsibilities:**
  - Storing user, family, and device metadata.
  - Storing time-series location and status updates (may need partitioning as it grows).

## Data Flow (Phase 1 & 2)
1. **Authentication:** Client (Mobile/Web) authenticates with Backend and receives a JWT token.
2. **Registration:** Mobile app registers its unique `android_id` with the Backend.
3. **Data Sync:** Mobile app periodically sends POST requests containing location/status to the Backend.
4. **Monitoring:** Web dashboard requests the latest state from the Backend to render the UI.

## Future Scale (Phase 8+)
- Implement Redis and Celery for background processing of heavy AI tasks and alert triggers.
- Use Django Channels for real-time WebSocket communication instead of polling for live location updates.
