#!/bin/bash
echo " =====| (C) Author	of	the	Project	-Engineer Nicola	Lombardi|===== "
echo " Compiling aoa_to_1d.c..."
gcc -o aoa_to_1d aoa_to_1d.c -lm
if [ $? -ne 0 ]; then
    echo "[X] Compilation failed. Check aoa_to_1d.c"
    exit 1
fi
echo "[>yes<] Compilation completed."

echo " START the test suite..."
python3 test_pipe.py
if [ $? -eq 0 ]; then
    echo "[>yes<]  ALL TESTS PASS!"
else
    echo "[X] SOME TESTS FAILED."
    exit 1
fi

echo "... temporary files cleaning ..."
rm -f aoa_to_1d
rm -f *.fifo
rm -f output.csv expected_output.csv input.csv

echo "[>yes<] Clean completed."
