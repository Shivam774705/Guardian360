# Guardian360 Database Schema (Initial)

This document outlines the initial database tables required for Phase 1 (Users, Families, Devices). We will use Django's ORM, so this schema translates directly to Django models.

## App: Accounts

### `User` (Custom User Model)
- `id`: UUID (Primary Key)
- `email`: String (Unique)
- `password`: String (Hashed)
- `first_name`: String
- `last_name`: String
- `phone_number`: String (Optional)
- `is_active`: Boolean
- `is_staff`: Boolean
- `created_at`: DateTime
- `updated_at`: DateTime

## App: Family

### `Family`
- `id`: UUID (Primary Key)
- `name`: String (e.g., "Smith Family")
- `created_by`: ForeignKey(`User`)
- `created_at`: DateTime

### `FamilyMember`
- `id`: UUID (Primary Key)
- `family`: ForeignKey(`Family`)
- `user`: ForeignKey(`User`)
- `role`: String (Choices: 'Admin', 'Member')
- `joined_at`: DateTime
- *Constraint: A user can only have one active role in a specific family.*

### `FamilyInvite`
- `id`: UUID (Primary Key)
- `family`: ForeignKey(`Family`)
- `invited_by`: ForeignKey(`User`)
- `email`: String (Email of the person being invited)
- `token`: String (Unique, used for invite link)
- `status`: String (Choices: 'Pending', 'Accepted', 'Rejected', 'Expired')
- `created_at`: DateTime
- `expires_at`: DateTime

## App: Devices

### `Device`
- `id`: UUID (Primary Key)
- `user`: ForeignKey(`User`)
- `device_model`: String
- `manufacturer`: String
- `android_version`: String
- `android_id`: String (Unique device identifier)
- `registered_at`: DateTime
- `last_seen`: DateTime (Nullable)
- `is_active`: Boolean (Default: True)

### `DeviceStatus`
- `id`: UUID (Primary Key)
- `device`: ForeignKey(`Device`)
- `battery_percentage`: Integer (0-100)
- `is_charging`: Boolean
- `network_type`: String (Choices: 'Wi-Fi', 'Mobile', 'Offline')
- `is_gps_enabled`: Boolean
- `storage_total`: BigInteger (bytes)
- `storage_used`: BigInteger (bytes)
- `ram_total`: BigInteger (bytes)
- `ram_used`: BigInteger (bytes)
- `timestamp`: DateTime (When this status was recorded)
