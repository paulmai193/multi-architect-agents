#!/usr/bin/env bash
set -euo pipefail

: "${CONFIG_PATH:=/app/config.yaml}"
: "${CHARTER_PATH:=/app/examples/charter.yaml}"

echo "Using config: $CONFIG_PATH"
echo "Using charter: $CHARTER_PATH"

python - <<'PY'
import yaml, os
cfg_path = os.getenv('CONFIG_PATH','/app/config.yaml')
try:
    cfg = yaml.safe_load(open(cfg_path,'r'))
except Exception as e:
    print(f"Failed to read config: {e}")
    cfg = {}
prov = os.getenv('PROVIDER', cfg.get('provider','openai'))
model = os.getenv('MODEL', cfg.get('model','gpt-4o-mini'))
print(f"Provider: {prov}")
print(f"Model: {model}")
PY

python /app/main.py --charter "$CHARTER_PATH" --config "$CONFIG_PATH"
echo "Done. Check /app/out"
