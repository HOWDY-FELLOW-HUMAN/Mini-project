Decimal to Fraction Converter
A command-line Python utility that converts any decimal into its simplest fractional form — including repeating decimals like 0.3333... → 1/3.
Inspired by the fraction display feature in Desmos, where decimals snap into clean fractions automatically. I wanted to understand how that worked under the hood, so I built it myself.
How to Run
bashpython converter.py
Usage
--- Decimal to Fraction Converter ---
Type 'exit' to quit.

Enter decimal (e.g., 2.8): 0.333333
Fractional Value: 1/3

Enter decimal (e.g., 2.8): 2.8
Fractional Value: 14/5

Enter decimal (e.g., 2.8): exit
Closing converter. Goodbye!
How It Works
Uses Python's built-in fractions.Fraction with limit_denominator() to find the cleanest rational approximation of any decimal input — the same logic that makes repeating decimals resolve correctly.
Built With
Python 3
fractions module (standard library — no installs needed)
