# Solution as described in:
# https://dida.do/blog/managing-layered-requirements-with-pip-tools
.DEFAULT_GOAL	:= help
PROJECT_NAME	:=
PYTHON_VERSION	:= 3.13
PATH_TO_ROOT 	:= $(shell git rev-parse --show-toplevel)

.PHONY: help
help:  ## this help section
	@awk 'BEGIN {FS = ":.*##"; printf "\nusage:\n  make \033[36m<target>\033[0m\n"} /^[a-zA-Z_-]+:.*?##/ { printf "  \033[36m%-22s\033[0m %s\n", $$1, $$2 } /^##@/ { printf "\n\033[1m%s\033[0m\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

##@ Manage Requirements as described in https://dida.do/blog/managing-layered-requirements-with-pip-tools
# Configuration for pip-compile command
PIP_COMPILE := pip-compile --quiet --no-header --allow-unsafe --resolver=backtracking

# Directory where .in and .txt files are located.
REQ_DIR := requirements
C_FILE := constraints.txt


$(REQ_DIR)/constraints.txt: $(REQ_DIR)/*.in ## Generate the constraints.txt file without any constraints.
	CONSTRAINTS=/dev/null $(PIP_COMPILE) --strip-extras --output-file $(REQ_DIR)/$(C_FILE) $^

$(REQ_DIR)/%.txt: $(REQ_DIR)/%.in $(REQ_DIR)/$(C_FILE) ## Generate .txt requirement files from .in files using constraints.txt as constraints.
	CONSTRAINTS=$(C_FILE) $(PIP_COMPILE) --no-annotate --output-file $@ $<

.PHONY: all
all: $(REQ_DIR)/constraints.txt $(addprefix $(REQ_DIR)/, $(addsuffix .txt, $(basename $(notdir $(wildcard $(REQ_DIR)/*.in))))) ## Main target to generate all .txt requirement files.

.PHONY: clean
clean: ## Clean up generated .txt files and constraints.txt.
	rm -rf $(REQ_DIR)/constraints.txt $(addprefix $(REQ_DIR)/, $(addsuffix .txt, $(basename $(notdir $(wildcard $(REQ_DIR)/*.in)))))

.PHONY: update-requirements
update-requirements: clean all ## Update all .txt requirement files by first cleaning then regenerating them.


##@ Docker commands
DOCKER_REGISTRY := ghcr.io/dohle-ram/retail-boost-next
DOCKER_TAG := latest
LOCAL_IMAGE_NAME := revenue_forecast_app:$(DOCKER_TAG)

.PHONY: pull-image
pull-image: ## Pull the latest image from the GitHub Container Registry.
	docker pull $(DOCKER_REGISTRY):main

.PHONY: run-ghcr
run-ghcr: ## Run the Docker container build from the GitHub Container Registry (created by GitHub Actions).
	docker run \
		--rm \
		--publish 8502:8501 \
		--mount type=bind,source=$(PATH_TO_ROOT)/data,target=/app/data \
		$(DOCKER_REGISTRY):latest

.PHONY: build
build: ## Build the Docker image locally.
	docker build \
		--tag revenue_forecast_app:latest \
		--file Dockerfile \
		.

.PHONY: run-local
run-local: ## Run the Docker container build from the local Dockerfile.
	docker run \
		--rm \
		--publish 8502:8501 \
		--mount type=bind,source=$(PATH_TO_ROOT)/data,target=/app/data \
		revenue_forecast_app:latest


##@ Manage Data
LOCAL_DATA_DIR:=./data/
REMOTE_DATA_DIR:="retail@neuron2:/home/retail/dohle-apps/$(PROJECT_NAME)/data/"
EXCLUDE:="--exclude=raw"

.PHONY: pull-data
pull-data: ## Pull data from remote (neuron2).
	@echo "Pulling data from remote ..."
	@rsync $(EXCLUDE) -avzhe ssh $(REMOTE_DATA_DIR) $(LOCAL_DATA_DIR)

.PHONY: push-data
push-data: ## Push data to remote (neuron2).
	@echo "Pushing data to remote ..."
	@rsync $(EXCLUDE) -avzhe ssh $(LOCAL_DATA_DIR) $(REMOTE_DATA_DIR)
