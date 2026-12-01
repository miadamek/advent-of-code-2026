# Advent of Code 2026

This repository contains my solutions to the puzzles from [Advent of Code 2026](https://adventofcode.com/2026/).

A small side project made for fun, learning, and improving my problem-solving skills.

## Repository Structure

```text
Advent-of-Code-2026/
│
├── main.py
│
├── Day01/
│   ├── __init__.py
│   ├── README.md
│   ├── input.txt
│   ├── solution1.py
│   └── solution2.py
│
├── Day02/
│   ├── __init__.py
│   ├── README.md
│   ├── input.txt
│   ├── solution1.py
│   └── solution2.py
│
├── ...
│
├── Day12/
│   ├── __init__.py
│   ├── README.md
│   ├── input.txt
│   ├── solution1.py
│   └── solution2.py
│
├── .gitignore
└── README.md
```

## Structure Overview

- `main.py` – main program for selecting and executing solutions.
- `DayXX/` – directory containing solutions and input data for each day.
- `__init__.py` – marks each day directory as a Python package.
- `README.md` – link to the corresponding day's Advent of Code challenge.
- `input.txt` – input data for the corresponding day.
- `solution1.py` – solution for Part 1.
- `solution2.py` – solution for Part 2.

## Input Files

Personal puzzle input files (`input.txt`) are excluded from this repository via `.gitignore`. To run the solutions, place your own input files in the corresponding `DayXX/` directories.

## How to Run

Make sure you have Python installed.

Run the program from the repository's root directory:

```bash
python3 main.py
```

## Technologies

- Python 3
- pathlib
- importlib
