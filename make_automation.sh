#!/bin/bash
# to avoid error use: chmod +x make_automation.sh
# make_automation.sh - Compiles using Makefile and runs the test suite.


echo " =====| (C) Author	of	the	Project	-Engineer Nicola	Lombardi|===== "
echo " Compiling aoa_to_1d.c using Makefile... more efficient !"
# Use 'make' to compile the C program
make

if [ $? -ne 0 ]; then
    echo "[X] Compilation failed via Makefile. Check aoa_to_1d.c or Makefile."
    exit 1
fi
echo "[>yes<] Compilation completed via Makefile."

echo " START the test suite (via test_pipe.py)..."
# Execute the test suite
python3 test_pipe.py

if [ $? -eq 0 ]; then
    echo "[>yes<]  ALL TESTS PASS!"
else
    echo "[X] SOME TESTS FAILED."
    exit 1
fi

echo "... temporary files cleaning ..."
# Clean up files created by the flow (aoa_to_1d executable will be removed by the clean target)
rm -f *.fifo
rm -f output.csv

# Optionally clean the executable if 'make clean' is not run
# rm -f aoa_to_1d

echo "[>yes<] Clean completed."