#!/usr/bin/env bash
# exit on error
set -o errexit

python -m pip install --upgrade pip
pip install -r backend/requirements.txt

# Run migrations
cd backend
python manage.py migrate

# Collect static files (if any)
# python manage.py collectstatic --no-input
