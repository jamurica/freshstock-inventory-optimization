"""Uruchom odrębny test stresowy A6 i zachowaj konfigurację przebiegu."""

import argparse
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

import yaml

from src.experiments import CONFIG_FILES, run_experiments

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = ("S0", "S3", "S4")


def run_stress(config_dir, output_dir):
    config_dir, output_dir = Path(config_dir), Path(output_dir)
    if output_dir.exists():
        raise FileExistsError(f"Katalog docelowy już istnieje: {output_dir}. Wskaż nowy katalog.")

    condition = yaml.safe_load((config_dir / "stress_a6.yaml").read_text(encoding="utf-8"))
    if condition != {"shelf_life_multiplier": 0.4, "from": "warmup"}:
        raise ValueError("A6 wymaga mnożnika 0.4 od początku rozgrzewki.")

    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output_dir.parent, prefix=f".{output_dir.name}-") as temp:
        staging = Path(temp)
        snapshot = staging / "config_snapshot"
        snapshot.mkdir()
        for name in CONFIG_FILES:
            copyfile(config_dir / name, snapshot / name)
        simulation = snapshot / "simulation.yaml"
        settings = yaml.safe_load(simulation.read_text(encoding="utf-8"))
        settings["sensitivity"]["A6"] = condition
        simulation.write_text(yaml.safe_dump(settings, sort_keys=False), encoding="utf-8")

        results = staging / "artifacts"
        manifest = run_experiments(snapshot, results, ["A6"], SCENARIOS, settings["seeds"],
                                   settings["measurement_days"])
        snapshot.rename(results / snapshot.name)
        results.rename(output_dir)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results" / "runs" / "a6",
                        help="Nowy katalog wyjściowy")
    args = parser.parse_args()
    try:
        manifest = run_stress(ROOT / "config", args.output_dir)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    runs = len(manifest["scenario_ids"]) * len(manifest["seeds"])
    print(f"Zapisano A6 ({runs} przebiegów) w {args.output_dir}.")


if __name__ == "__main__":
    main()
