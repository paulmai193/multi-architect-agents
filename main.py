import argparse
import os
import yaml
from src.orchestrator import Orchestrator

def load_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def ensure_dir(p):
    os.makedirs(p, exist_ok=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Multi-agent EA/SA document generator")
    parser.add_argument("--charter", required=True, help="YAML charter describing the request")
    parser.add_argument("--config", default="config.yaml", help="Configuration file")
    args = parser.parse_args()

    config = load_yaml(args.config)
    charter = load_yaml(args.charter)

    out_dir = config.get("io", {}).get("output_dir", "out")
    ensure_dir(out_dir)

    orchestrator = Orchestrator(config=config)
    orchestrator.run(charter=charter)
    print(f"✅ Documents generated in: {out_dir}")
