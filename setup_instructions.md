# Database Setup and Server Start

## 1. Setup Database and Run Migrations

```bash
# Navigate to project directory
cd /tmp/cloud_inventory_system

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create PostgreSQL database (if using PostgreSQL)
createdb cloud_inventory

# Or for MySQL, create database:
# mysql -u root -p
# CREATE DATABASE cloud_inventory;

# Copy environment file and configure
cp .env.example .env

# Edit .env file with your database credentials:
# SECRET_KEY=your-secret-key-here
# DEBUG=True
# DB_NAME=cloud_inventory
# DB_USER=postgres
# DB_PASSWORD=your-password
# DB_HOST=localhost
# DB_PORT=5432

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

## 2. Create Superuser and Start Server

```bash
# Create superuser account
python manage.py createsuperuser

# Start development server
python manage.py runserver

# Access the application at: http://127.0.0.1:8000/
# Admin panel at: http://127.0.0.1:8000/admin/
```

## 3. Initial Setup

1. Login to admin panel with superuser credentials
2. Create regular users and mark admin users with `is_admin=True`
3. Add clouds with specifications and hourly rates
4. Create tenants by slicing cloud resources
5. Users can now register and book available tenants