#!/bin/bash
# ----------------------------------------------------------------------
# Setup Script for the REAL TIME BLE TRACKER SYSTEM Linux/WSL Environment
# This script ensures all system dependencies are installed and
# script files are correctly formatted.
# ----------------------------------------------------------------------

# Define colors for better terminal output
RED='\033[0;31m'
GREEN='\033[0;32m'
NC='\033[0m' # No Color

echo -e "${GREEN}=====================================================================${NC}"
echo -e "${GREEN}               STARTING LINUX/WSL ENVIRONMENT SETUP                  ${NC}"
echo -e "${GREEN}=====================================================================${NC}"

## 1. System Update and Essential Package Installation

echo -e "\n${GREEN}### 1. SYSTEM UPDATE AND ESSENTIAL DEPENDENCIES INSTALLATION ###${NC}"

# Execute system update
echo "-> Running 'sudo apt update'..."
sudo apt update

# Install GCC compiler (part of build-essential), dos2unix, tree, Python 3, and pip
REQUIRED_PACKAGES="build-essential dos2unix tree python3 python3-pip"
echo "-> Installing required system packages: ${REQUIRED_PACKAGES}..."
sudo apt install -y ${REQUIRED_PACKAGES}

if [ $? -ne 0 ]; then
    echo -e "${RED}[ERROR] Failed to install required system packages. Please check sudo permissions.${NC}"
    exit 1
fi
echo -e "${GREEN}[SUCCESS] System packages (GCC, dos2unix, tree, Python 3) installed.${NC}"

## 2. Python Dependency Installation

echo -e "\n${GREEN}### 2. PYTHON LIBRARIES INSTALLATION (PIP) ###${NC}"

# Only external dependencies (like pandas) need 'pip install'.
# cmd, logging, os, subprocess, shlex, statistics, collections, sys, filecmp, time are
# part of the Python Standard Library and do not need to be installed via pip.
REQUIRED_PYTHON_LIBS="pandas"
echo "-> Installing required Python libraries: ${REQUIRED_PYTHON_LIBS}..."
python3 -m pip install ${REQUIRED_PYTHON_LIBS}

if [ $? -ne 0 ]; then
    echo -e "${RED}[ERROR] Failed to install Python libraries via pip. Check your pip installation.${NC}"
    exit 1
fi
echo -e "${GREEN}[SUCCESS] Python dependencies installed.${NC}"

## 3. Script Format Conversion (dos2unix)

echo -e "\n${GREEN}### 3. SCRIPT FORMAT CONVERSION (dos2unix) ###${NC}"
echo "-> Running 'dos2unix' on all *.sh files for Bash compatibility..."

# Executes dos2unix on all .sh files in the current directory
for file in *.sh; do
    if [ -f "$file" ]; then
        dos2unix "$file"
    fi
done

echo -e "${GREEN}[SUCCESS] dos2unix conversion completed. Bash scripts are ready.${NC}"

## 4. Setting Execution Permissions

echo -e "\n${GREEN}### 4. SETTING EXECUTION PERMISSIONS ###${NC}"
echo "-> Assigning execution permissions (+x) to all Bash scripts..."
chmod +x *.sh

echo -e "${GREEN}[SUCCESS] Permissions updated.${NC}"


## 5. Final Instructions

echo -e "\n${GREEN}=====================================================================${NC}"
echo -e "${GREEN}             ENVIRONMENT SETUP COMPLETED SUCCESSFULLY!                 ${NC}"
echo -e "${GREEN}=====================================================================${NC}"

echo -e "\nYour environment is now ready. You can:"
echo "1. Run the full automation and tests with: ${GREEN}./make_automation.sh${NC}"
echo "2. Launch the interactive CLI with: ${GREEN}python3 main.py${NC}"