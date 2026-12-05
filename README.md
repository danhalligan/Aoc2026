# Advent of Code 2026

My Python solutions for [Advent of Code 2026](https://adventofcode.com/2026),
plus small scripts for downloading puzzle inputs and running solutions.

## Layout

```text
AoC2026/
├── scripts/
│   ├── download_input.py  # input downloader
│   └── run.py             # solution runner
├── requirements.txt    # script dependencies
├── .env                # your AOC_SESSION cookie (see below)
├── day01/
│   ├── solution.py     # prints Part A and Part B answers
│   └── in.txt          # puzzle input (downloaded, git-ignored)
├── day02/ ...
└── day25/
```

Each day lives in its own `dayXX/` folder. Puzzle inputs (`*/in.txt`) are
git-ignored, as are scratch files matching `*/solution_v*.py` and `*/test*`.

## Setup

Create a virtual environment (optional but recommended) and install the
scripts' dependencies:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The downloader uses [`advent-of-code-data`](https://pypi.org/project/advent-of-code-data/)
(`aocd`) and [`python-dotenv`](https://pypi.org/project/python-dotenv/); the
runner uses [`typer`](https://typer.tiangolo.com/).

### Getting your session cookie

Inputs are personal, so downloading requires your Advent of Code session
cookie:

1. Log in at <https://adventofcode.com>.
2. Open your browser's developer tools and find the `session` cookie for
   `adventofcode.com`.
3. Create a `.env` file in the repository root:

   ```sh
   AOC_SESSION=your_session_cookie_value
   ```

Keep this value private and never commit it (`.env` is not currently listed in
`.gitignore`, so consider adding it).

## Downloading input

Download the latest released puzzle input:

```sh
python scripts/download_input.py

```

Optionally pass a specific day (1-25), using the same year as the latest puzzle:

```sh
python scripts/download_input.py 1
```

The script downloads the latest released puzzle input using Advent of Code's
US Eastern timezone and saves it to `dayXX/in.txt` beside the script, replacing
that file if it already exists. Outside December, it uses the previous year's
day 25; after December 25, it uses the current year's day 25.

For example, `python scripts/download_input.py 3` saves `day03/in.txt` and prints:

```text
Saved 2026 day 03 input to /path/to/AoC2026/day03/in.txt
```

If `AOC_SESSION` is missing or empty, the script exits with an error asking you
to set it in `.env`.

## Running solutions

Run all available days (those with both `solution.py` and `in.txt`) from the
repository root with the runner:

```sh
python scripts/run.py
```

Or run a single day:

```sh
python scripts/run.py 1
```

The runner executes `dayXX/solution.py` from inside that day's folder (the
solutions read `in.txt` relative to the current directory). When a specific day
is requested, it exits with an error if the solution or its `in.txt` is
missing. Use `--help` for usage.
You can also run a solution directly, as long as you do it from inside its
folder:

```sh
cd day01
python solution.py
```

Each solution prints its answers:

```text
Part A: ...
Part B: ...
```

## Troubleshooting

- **`Set AOC_SESSION in .env before downloading input.`** – `.env` is missing,
  or `AOC_SESSION` is empty. It must be in the repository root.
- **Authentication or "puzzle not unlocked" errors** – your session cookie may
  have expired (log in again and copy a fresh one), or the puzzle hasn't been
  released yet (puzzles unlock at midnight US Eastern).
- **`FileNotFoundError: in.txt`** – download the input first, and if running
  `solution.py` directly, do it from inside its `dayXX/` folder (or use
  `scripts/run.py`).
