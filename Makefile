ifeq ($(OS),Windows_NT)
    PYTHON = env/Scripts/python.exe
else
    PYTHON = env/bin/python
endif

MANAGE = $(PYTHON) manage.py

.PHONY: install migrate makemigrations run test superuser

install:
	python -m venv env
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements.txt

makemigrations:
	$(MANAGE) makemigrations

migrate:
	$(MANAGE) migrate

run:
	$(MANAGE) runserver 0.0.0.0:8000

test:
	$(MANAGE) test

superuser:
	$(MANAGE) createsuperuser
