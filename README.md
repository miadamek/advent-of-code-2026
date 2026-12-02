# Advent of Code 2026

This repository contains my solutions to the puzzles from [Advent of Code 2026](https://adventofcode.com/2026/).

A small side project made for fun, learning, and improving my problem-solving skills.

## Repository Structure

```text
Advent-of-Code-2026/
│
├── main.py
│
├── utils/
│   ├── __init__.py
│   └── downloader.py
│
├── Day01/
│   ├── __init__.py
│   ├── README.md
│   ├── input.txt          # not tracked by Git
│   ├── solution1.py
│   └── solution2.py
│
├── ...
│
├── requirements.txt
├── .env                   # not tracked by Git
├── .gitignore
└── README.md
```

## Structure Overview

- `main.py` – main program for selecting and executing solutions.
- `DayXX/` – directory containing solutions and input data for each day.
- `__init__.py` – marks each day directory as a Python package.
- `README.md` – link to the corresponding day's Advent of Code challenge.
- `input.txt` – input data for the corresponding day (not tracked by Git).
- `solution1.py` – solution for Part 1.
- `solution2.py` – solution for Part 2.
- `utils/` – directory containing utility modules.
- `downloader.py` – handles downloading and saving puzzle input data.
- `.env` – stores the Advent of Code session token (not tracked by Git).
- `requirements.txt` – lists the required Python dependencies.

## Input Files

Personal puzzle input files (`input.txt`) are excluded from this repository via `.gitignore`.

The program can download input files automatically using the Advent of Code session token stored in a local `.env` file.

### Setting up automatic downloads

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Log in to [Advent of Code](https://adventofcode.com/).
3. Open your browser's Developer Tools (F12).
4. Navigate to the **Application** tab (Chrome/Edge).
5. Under **Storage → Cookies**, select `https://adventofcode.com`.
6. Find the cookie named `session` and copy its value.
7. Create a `.env` file in the repository root and add:

   ```env
   AOC_SESSION=your_session_token
   ```

**Important:** Keep your session token private. Do not share it or commit your `.env` file to Git.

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
- requests
- python-dotenv
