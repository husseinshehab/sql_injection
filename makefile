# Makefile for Vaccine SQLi tool

VENV_NAME ?= .venv
PYTHON ?= python3
PIP ?= $(VENV_NAME)/bin/pip
REQUIREMENTS ?= requirements.txt

.PHONY: all install clean run test activate

all: install

$(VENV_NAME)/bin/activate: requirements.txt
	@echo "Creating virtual environment..."
	@$(PYTHON) -m venv $(VENV_NAME)
	@echo "Installing dependencies..."
	@$(PIP) install --upgrade pip
	@$(PIP) install -r $(REQUIREMENTS)
	@echo "Virtual environment ready. Run 'make activate' to activate."

install: $(VENV_NAME)/bin/activate

requirements.txt:
	@echo "Creating requirements.txt..."
	@echo "requests>=2.25.1" > $(REQUIREMENTS)
	@echo "beautifulsoup4>=4.9.3" >> $(REQUIREMENTS)
	@echo "argparse>=1.4.0" >> $(REQUIREMENTS)

clean:
	@echo "Cleaning up virtual environment..."
	@rm -rf $(VENV_NAME)
	@rm -f requirements.txt

run: install
	@echo "Running Vaccine..."
	@$(VENV_NAME)/bin/python vaccine.py

test: install
	@echo "Running tests..."
	@$(VENV_NAME)/bin/python -m unittest discover -s tests

activate:
	@echo "Activating virtual environment. Run 'deactivate' to exit."
	@bash -c "source $(VENV_NAME)/bin/activate && exec bash"

help:
	@echo "Vaccine SQLi Tool Makefile Help"
	@echo "Commands:"
	@echo "  make install    - Create virtualenv and install dependencies"
	@echo "  make clean      - Remove virtualenv and clean up"
	@echo "  make run        - Run the Vaccine tool"
	@echo "  make test       - Run tests"
	@echo "  make activate   - Activate the virtual environment"
	@echo "  make help       - Show this help message"