import os
import runpy
from pathlib import Path
from typing import Annotated, Optional

import typer

ROOT = Path(__file__).resolve().parent.parent


def run_day(folder: Path) -> None:
    # Solutions open "in.txt" relative to the current directory.
    previous = Path.cwd()
    os.chdir(folder)
    try:
        runpy.run_path(str(folder / "solution.py"), run_name="__main__")
    finally:
        os.chdir(previous)


def main(
    day: Annotated[
        Optional[int],
        typer.Argument(min=1, max=25, help="Day to run (1-25). Omit to run all days."),
    ] = None,
) -> None:
    """Run solutions, printing the Part A and Part B answers."""
    if day is None:
        folders = [
            ROOT / f"day{d:02d}"
            for d in range(1, 26)
            if (ROOT / f"day{d:02d}" / "solution.py").is_file()
            and (ROOT / f"day{d:02d}" / "in.txt").is_file()
        ]
        if not folders:
            raise SystemExit("No days with both solution.py and in.txt found.")
        for folder in folders:
            typer.secho(f"~ Day {int(folder.name[3:])} ~", bold=True)
            run_day(folder)
            typer.secho()
        return

    folder = ROOT / f"day{day:02d}"
    solution = folder / "solution.py"
    if not solution.is_file():
        raise typer.BadParameter(f"{solution} does not exist.", param_hint="DAY")
    if not (folder / "in.txt").is_file():
        raise typer.BadParameter(
            f"{folder / 'in.txt'} is missing; run scripts/download_input.py first.",
            param_hint="DAY",
        )
    run_day(folder)


if __name__ == "__main__":
    typer.run(main)
