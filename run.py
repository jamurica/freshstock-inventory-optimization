"""Interfejs wiersza poleceń FreshStock."""

import argparse
from pathlib import Path

from src.experiments import run_mode

ROOT = Path(__file__).resolve().parent


def main() -> int:
    parser = argparse.ArgumentParser(description="FreshStock – interfejs eksperymentów.")
    parser.add_argument("--mode", required=True, choices=("generate", "quick", "full", "sensitivity", "plots"),
                        help="Tryb pracy")
    parser.add_argument("--output-dir", type=Path, help="Nowy katalog wyjściowy")
    args = parser.parse_args()

    if args.mode == "plots":
        parser.exit(1, "Tryb plots oczekuje na moduł wizualizacji agenta C.\n")
    default = ROOT / "data" / "synthetic" / "generate" if args.mode == "generate" else ROOT / "results" / "runs" / args.mode
    output_dir = args.output_dir if args.output_dir is not None else default
    try:
        manifest = run_mode(ROOT / "config", output_dir, args.mode)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Zapisano wyniki trybu {manifest['mode']} w {output_dir}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
