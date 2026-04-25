-include .env
-include vendors/deps-pipelines/shared/Makefile
-include Makefile.local

APP_NAME={{ cookiecutter.service_name }}
PROJECT_DIRECTORY_NAME={{ cookiecutter.pkg_name }}

CURRENT_UID := $(shell id -u):$(shell id -g)
HASH := $(shell git rev-parse HEAD)
DATE := $(shell date)
TAG := $(shell git describe || echo "latest")

.PHONY: config
## Show current docker-compose config
config:
	docker-compose -f docker-compose.yml config

.PHONY: install
## Install default environment settings
install:
	cp .env.example .env

.PHONY: login
## Login in docker registry
login:
	docker login ${REPOSITORY_URL}

.PHONY: prereq
prereq:
	docker network create deps-network || true

.PHONY: run-plugin
## Run plugin
run-plugin: | prereq
	docker-compose up $(APP_NAME)

.PHONY: run-jupyter
## Run jupyter notebook
run-jupyter: | prereq
	docker-compose up jupyter-$(APP_NAME)

.PHONY: prereq-tests
prereq-tests: | prereq
	docker-compose -f docker-compose.yml down -v

.PHONY: run
## Run service
run: | prereq
	docker-compose up -d

.PHONY: logs
## Open service logs
logs:
	docker-compose logs -f

.PHONY: status
## Get running status information
status:
	docker-compose ps

.PHONY: stop
## Stop running services
stop:
	docker-compose stop

.PHONY: build
## Build containers
build:
	docker-compose build \
	--build-arg BUILD_HASH=$(HASH) \
	--build-arg BUILD_TAG=$(TAG) \
	--build-arg BUILD_DATE="$(DATE)"

.PHONY: format
## Apply black & isort code formatting
format:
	@#@ Run formatting using black and isort
	docker-compose run --rm $(APP_NAME) sh -c "black $(PROJECT_DIRECTORY_NAME) && isort $(PROJECT_DIRECTORY_NAME)"

.PHONY: format-check
## Check for correct code format
format-check:
	@#@ Run formatting using black and isort
	docker-compose run --rm $(APP_NAME) sh -c "black $(PROJECT_DIRECTORY_NAME) --check && isort $(PROJECT_DIRECTORY_NAME) --check"

.PHONY: lint
## Check code using linters
lint:
	docker-compose run --rm --no-deps $(APP_NAME) flake8 $(PROJECT_DIRECTORY_NAME)

.PHONY: mypy
## Check code using mypy
mypy:
	docker-compose run --rm --no-deps $(APP_NAME) mypy $(PROJECT_DIRECTORY_NAME)

.PHONY: tests-unit
## Run unit tests
tests-unit:
	@echo "Ok"

.PHONY: tests-integration
## Run integration tests
tests-integration:
	@echo "Ok"

static-check: mypy lint format-check
	## Run static-check tools
	@echo 'No issues found :)'

.PHONY: tests
## Run all tests
tests: | tests-unit tests-integration
	@echo 'Done'

.PHONY: shell
## Open poetry shell
shell:
	docker-compose run -u root --rm $(APP_NAME) bash

.PHONY: clean
clean:
	## Clean junk files
	find . -name \*.pyc -delete
	find . -name __pycache__ -exec rm -rf {} \;
	rm -rf *.egg-info


.PHONY: coverage
## Get code coverage report
coverage:
	@echo "Ok"

.PHONY: ci
## Run CI checks
ci: | prereq static-check prereq-tests format-check lint mypy tests coverage
	@echo "Done"

.PHONY: build-prod
build-prod:
	$(call build_service,$(APP_NAME),./etc/{{ cookiecutter.project_slug }}/Dockerfile)

.PHONY: push
push:
	$(call push_service,$(APP_NAME))

.PHONY: deliver
deliver: | build-prod push

.PHONY: tag
tag:
	$(call tag_service,$(APP_NAME))

.PHONY: pull
pull:
	$(call pull_service,$(APP_NAME))

.PHONY: helm-upgrade-service
helm-upgrade-service:
	helm upgrade --install $(CI_PROJECT_NAME) .helm/services \
				--values .helm/services/values.yaml $(ADDITIONAL_VALUES) \
				--set registry=$(REPOSITORY_URL) \
				--set image.tag=$(CI_COMMIT_SHORT_SHA) \
				--timeout 300s \
				--atomic \
				--wait \
				--debug \
				--namespace $(NAMESPACE)

.PHONY: helm-upgrade
helm-upgrade:
	make helm-upgrade-service

.PHONY: helm-deployment-rollback
helm-deployment-rollback:
	helm rollback --namespace $(NAMESPACE) $(CI_PROJECT_NAME) 0

.PHONY: helm-rollback
helm-rollback:
	make helm-deployment-rollback
