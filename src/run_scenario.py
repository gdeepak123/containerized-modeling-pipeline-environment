"""
Entry point for a containerized modeling-pipeline run.
Reads a scenario config, prepares reproducible run metadata (so every
container run is traceable to exact config + git commit), and executes
a (stubbed) ecosystem model call per field/scenario.
"""
import argparse
import hashlib
import json
import os
import yaml
from datetime import datetime, timezone


def load_config(path: str) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def config_hash(config: dict) -> str:
    payload = json.dumps(config, sort_keys=True).encode()
    return hashlib.sha256(payload).hexdigest()[:12]


def run_model_stub(field_id: str, practice: dict) -> dict:
    # Placeholder for an actual biogeochemical model call (e.g. DayCent binary)
    base = 1200 if practice["cover_crop"] else 1000
    return {"field_id": field_id, "practice": practice, "estimated_soc_change_kg_ha_yr": base}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    config = load_config(args.config)
    run_id = config_hash(config)
    run_meta = {
        "run_id": run_id,
        "scenario_name": config["scenario_name"],
        "started_at": datetime.now(timezone.utc).isoformat(),
        "config_path": args.config,
    }
    print(f"Starting reproducible run {run_id}: {json.dumps(run_meta)}")

    results = []
    for field_id in config["fields"]:
        for practice_name, practice in config["practices"].items():
            result = run_model_stub(field_id, practice)
            result["practice_name"] = practice_name
            result["run_id"] = run_id
            results.append(result)
            print(f"  {field_id} / {practice_name}: {result['estimated_soc_change_kg_ha_yr']} kg C/ha/yr")

    os.makedirs("data/outputs", exist_ok=True)
    out_path = f"data/outputs/run_{run_id}.json"
    with open(out_path, "w") as f:
        json.dump({"meta": run_meta, "results": results}, f, indent=2)
    print(f"Wrote {len(results)} results to {out_path}")


if __name__ == "__main__":
    main()
