ifeq ($(OS),Windows_NT)
	RM = rmdir /s /Q
else
	RM = rm -rf
endif


# check if python3.11 is installed
$(info "Checking for python3.11...")
PYTHON3_11 := $(shell command -v python3.11 2> /dev/null)

# set the python variable based on whether python3.11 is installed
ifeq ($(PYTHON3_11),)
$(info "python3.11 is not installed") 
python = python3
else
$(info "python3.11 is installed") 
python = python3.11
endif

VENV = venv
PYTHON = $(VENV)/bin/$(python)
PIP = $(VENV)/bin/pip

run: $(VENV)/bin/activate
	$(PYTHON) game.py


$(VENV)/bin/activate: requirements.txt
	$(python) -m venv $(VENV)
	$(PIP) install -r requirements.txt

clean:
	$(RM)  __pycache__
	$(RM)  $(VENV)
