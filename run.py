"""Interfejs wiersza poleceń FreshStock na etapie bootstrapu."""

import argparse
from pathlib import Path


def generate(output_dir: Path | None) -> None:
    raise NotImplementedError("Tryb generate nie jest jeszcze zaimplementowany.")


def quick(output_dir: Path | None) -> None:
    raise NotImplementedError("Tryb quick nie jest jeszcze zaimplementowany.")


def full(output_dir: Path | None) -> None:
    raise NotImplementedError("Tryb full nie jest jeszcze zaimplementowany.")


def sensitivity(output_dir: Path | None) -> None:
    raise NotImplementedError("Tryb sensitivity nie jest jeszcze zaimplementowany.")


def plots(output_dir: Path | None) -> None:
    raise NotImplementedError("Tryb plots nie jest jeszcze zaimplementowany.")


def main() -> int:
    handlers = {
        "generate": generate,
        "quick": quick,
        "full": full,
        "sensitivity": sensitivity,
        "plots": plots,
    }
    parser = argparse.ArgumentParser(description="FreshStock – interfejs eksperymentów.")
    parser.add_argument("--mode", required=True, choices=handlers, help="Tryb pracy")
    parser.add_argument("--output-dir", type=Path, help="Katalog wyjściowy")
    args = parser.parse_args()
    try:
        handlers[args.mode](args.output_dir)
    except NotImplementedError as error:
        parser.exit(1, f"{error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
