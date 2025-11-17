# GPU Setup Notes

## Host prerequisites
- Linux with NVIDIA GPU and drivers
- NVIDIA Container Toolkit installed and Docker restarted
- Test: `docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi`

## Compose profiles
- `gpu`: runs the app image built from `Dockerfile.gpu` and requests GPUs
- `ollama-gpu`: starts an Ollama service with GPU, exposes port 11434

## Example flows
1) App with GPU (if you later add GPU workloads inside app):
```bash
docker compose --profile gpu up --build ea-sa-generator-gpu
```

2) Ollama with GPU in compose, app CPU-only:
```bash
docker compose --profile ollama-gpu up --build -d ollama
# Wait until healthy, then pull a model
docker exec -it ollama ollama pull llama3.1:8b
# Run the app (CPU container) and access Ollama at http://localhost:11434
# or set config.yaml -> ollama.base_url: http://ollama:11434 if you prefer service DNS
```
