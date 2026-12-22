VENV = venv

ifeq ($(OS),Windows_NT)
###########################################################
####       WINDOWS   ######################################
###########################################################
RM = rmdir /s /Q
BIN = Scripts
EXE = .exe

# check if python3.11 is installed on windows (py launcher first, then python)
$(info "[WINDOWS] Checking for python3.11...")
ifneq ($(findstring Python 3.11,$(shell py -3.11 --version 2>&1)),)
python = py -3.11
else ifneq ($(findstring Python 3.11,$(shell python --version 2>&1)),)
python = python
$(info "[WINDOWS] Using python: $(python)")
else
$(info [WINDOWS] python3.11 is not installed)
$(info "[WINDOWS] Using python: $(python)")
python = python
endif
############# End of Windows specific settings #######################


###########################################################
####       LINUX / MAC   ##################################
###########################################################
else
RM = rm -rf
BIN = bin
EXE =

# check if python3.11 is installed
$(info "[LINUX] Checking for python3.11...")
PYTHON3_11 := $(shell command -v python3.11 2> /dev/null)

# set the python variable based on whether python3.11 is installed
ifeq ($(PYTHON3_11),)
$(info "[LINUX] python3.11 is not installed")
python = python3
else
$(info "[LINUX] python3.11 is installed")
python = python3.11
endif
############# End of Linux specific settings #######################
endif

PYTHON = $(VENV)/$(BIN)/python$(EXE)
PIP = $(VENV)/$(BIN)/pip$(EXE)

run: $(VENV)/$(BIN)/activate
	$(PYTHON) game.py


$(VENV)/$(BIN)/activate: requirements.txt
	$(python) -m venv $(VENV)
	$(PIP) install -r requirements.txt

clean:
	$(RM)  __pycache__
	$(RM)  $(VENV)
