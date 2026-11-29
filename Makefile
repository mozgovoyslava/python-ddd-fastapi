DC = docker compose
EXEC = docker exec -it
LOGS = docker logs
APP_FILE = docker_compose/app.yaml
APP_CONTAINER = main-app
STORAGES_FILE = docker_compose/storages.yaml
MESSAGING_FILE = docker_compose/messaging.yaml
ENV = --env-file .env
COMPOSE = $(DC) $(ENV) -f $(APP_FILE) -f $(STORAGES_FILE) -f $(MESSAGING_FILE)


.PHONY: app
app:
	$(COMPOSE) up --build -d main-app

.PHONY: app-down
app-down:
	$(COMPOSE) rm --stop --force main-app

.PHONY: app-logs
app-logs:
	$(LOGS) $(APP_CONTAINER) -f

.PHONY: app-python
app-python:
	$(EXEC) $(APP_CONTAINER) ipython

.PHONY: app-shell
app-shell:
	$(EXEC) $(APP_CONTAINER) bash

.PHONY: storages
storages:
	$(COMPOSE) up -d mongodb mongo-express

.PHONY: storages-down
storages-down:
	$(COMPOSE) rm --stop --force mongodb mongo-express

.PHONY: messaging
messaging:
	$(COMPOSE) up -d kafka kafka-ui

.PHONY: messaging-down
messaging-down:
	$(COMPOSE) rm --stop --force kafka kafka-ui

.PHONY: all
all:
	$(COMPOSE) up --build -d

.PHONY: down
down:
	$(COMPOSE) down
