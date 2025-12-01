# Cloud Inventory Management System

A Django-based web application for managing cloud resources, tenants, and bookings with cost calculation features.

## Features

- **User Management**: Registration, login, and user profiles
- **Cloud Inventory**: Admin can register clouds and their assets
- **Tenant Management**: Slice clouds into tenants with allocated resources
- **Booking System**: Users can book available tenants
- **Cost Calculation**: Calculate costs based on cloud pricing and tenant resource allocation
- **Billing**: Track costs for clouds and tenants

## Tech Stack

- **Backend**: Python + Django 4.2
- **Database**: PostgreSQL (with MySQL support)
- **Frontend**: Bootstrap 5 + Django Templates
- **Forms**: Django Crispy Forms

## Installation

1. **Clone and setup**:
```bash
cd /tmp/cloud_inventory_system
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Database setup**:
```bash
# Create PostgreSQL database
createdb cloud_inventory

# Copy environment file
cp .env.example .env
# Edit .env with your database credentials
```

3. **Django setup**:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Usage

1. **Admin Setup**:
   - Login as superuser
   - Create admin users and mark them as `is_admin=True`
   - Add clouds with their specifications and hourly rates

2. **Cloud Management**:
   - Admins can create clouds with CPU, RAM, storage specs
   - Set hourly rates for cost calculation
   - Create tenants by slicing cloud resources

3. **User Booking**:
   - Users can view available tenants
   - Book tenants for specific time periods
   - View booking history and costs

4. **Cost Tracking**:
   - View cloud utilization and costs
   - Track tenant-specific revenue
   - Generate billing reports

## Models

- **User**: Extended user model with company info
- **UserProfile**: Additional user profile data
- **Cloud**: Cloud infrastructure with resources and pricing
- **Tenant**: Sliced portions of clouds with allocated resources
- **Booking**: User reservations of tenants
- **CloudCost/TenantCost**: Cost tracking models
- **Invoice**: Billing records

## API Endpoints

- `/` - Login page
- `/register/` - User registration
- `/profile/` - User profile management
- `/inventory/dashboard/` - Main dashboard
- `/inventory/clouds/` - Cloud management (admin)
- `/booking/available/` - Available tenants
- `/booking/create/` - Create booking
- `/billing/cloud-costs/` - Cost analysis

## Cost Calculation

- **Cloud Cost**: `hourly_rate * total_hours_used`
- **Tenant Cost**: `(allocated_resources / total_cloud_resources) * cloud_hourly_rate * hours`

## Security Features

- User authentication and authorization
- Admin-only access to cloud management
- CSRF protection
- Secure file uploads for user avatars