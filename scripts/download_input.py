import argparse
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from aocd import get_data
from dotenv import dotenv_values


def latest_puzzle(now: datetime) -> tuple[int, int]:
    now = now.astimezone(ZoneInfo("America/New_York"))
    if now.month == 12:
        return now.year, min(now.day, 25)
    return now.year - 1, 25


def main() -> None:
    parser = argparse.ArgumentParser(description="Download Advent of Code input.")
    parser.add_argument(
        "day", nargs="?", type=int, choices=range(1, 26), help="day to download (1-25)"
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    session = dotenv_values(root / ".env").get("AOC_SESSION")
    if not session or not session.strip():
        raise SystemExit("Set AOC_SESSION in .env before downloading input.")

    year, day = latest_puzzle(datetime.now(ZoneInfo("America/New_York")))
    if args.day is not None:
        day = args.day
    data = get_data(session=session.strip(), year=year, day=day)
    destination = root / f"day{day:02d}" / "in.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(data, encoding="utf-8")
    print(f"Saved {year} day {day:02d} input to {destination}")


if __name__ == "__main__":
    main()
