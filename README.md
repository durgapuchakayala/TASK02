# TASK02 - CSV Validator

## What it does
This program reads sensor data from practice-data.csv
and checks if each value is NORMAL or ALERT.

## How it works
- If value > threshold -> ALERT
- If value <= threshold -> NORMAL
- If value is empty -> MISSING
- If value is < 0 or > 100 -> INVALID

## How to run
python simulator.py

## Files
- simulator.py - Main program
- practice-data.csv - Input data
- validation.csv - Expected results