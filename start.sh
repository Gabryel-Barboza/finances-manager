#!/bin/bash

# Aplicar migrações e rodar servidor django
python manage.py migrate
python manage.py runserver 0.0.0.0:8080