"""Interfejs wiersza poleceń FreshStock."""

import argparse
from pathlib import Path

from src.experiments import run_mode

ROOT = Path(__file__).resolve().parent


def run_plots(full_dir: Path, sensitivity_dir: Path, output_dir: Path) -> None:
    """Odtwórz tabele i wykresy z gotowych wyników."""
    from analysis.visualizations import generate_plots

    if output_dir.exists():
        raise FileExistsError(f"Katalog docelowy już istnieje: {output_dir}. Wskaż nowy katalog.")
    generate_plots(full_dir, sensitivity_dir, output_dir)


def main() -> int:
    parser = argparse.ArgumentParser(description="FreshStock – interfejs eksperymentów.")
    parser.add_argument("--mode", required=True, choices=("generate", "quick", "full", "sensitivity", "plots"),
                        help="Tryb pracy")
    parser.add_argument("--output-dir", type=Path, help="Nowy katalog wyjściowy")
    parser.add_argument("--full-dir", type=Path, help="Katalog wyników full (tylko dla plots)")
    parser.add_argument("--sensitivity-dir", type=Path, help="Katalog wyników sensitivity (tylko dla plots)")
    args = parser.parse_args()

    if args.mode != "plots" and (args.full_dir is not None or args.sensitivity_dir is not None):
        parser.error("--full-dir i --sensitivity-dir są dostępne tylko w trybie plots.")

    runs_dir = ROOT / "results" / "runs"
    default = ROOT / "data" / "synthetic" / "generate" if args.mode == "generate" else runs_dir / args.mode
    output_dir = args.output_dir or default
    try:
        if args.mode == "plots":
            run_plots(args.full_dir or runs_dir / "full", args.sensitivity_dir or runs_dir / "sensitivity", output_dir)
        else:
            run_mode(ROOT / "config", output_dir, args.mode)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Zapisano wyniki trybu {args.mode} w {output_dir}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
