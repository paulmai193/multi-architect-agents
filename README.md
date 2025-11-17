# Multi-Agent EA/SA Architecture Generator

This project generates TOGAF and ArchiMate/UML-based architecture documents using multi-agent AI agents:

- Enterprise Architect Agent (TOGAF)
- Solution Architect Agent (ArchiMate + UML via Mermaid)

Providers supported: OpenAI, Azure OpenAI, Anthropic (Claude), and Ollama (local).

Docker support includes CPU and GPU profiles, plus an optional Ollama GPU service.

## Quick Start (CPU)
```bash
# Build
docker build -t multi-architect-agents:latest .

# Run with OpenAI
docker run --rm   -e PROVIDER=openai   -e OPENAI_API_KEY="sk-..."   -v "$(pwd)/out:/app/out"   multi-architect-agents:latest
```

## Quick Start (GPU - App needs GPU inside container)
```bash
# Build and run using compose GPU profile (uses Dockerfile.gpu)
docker compose --profile gpu up --build ea-sa-generator-gpu
```

## Quick Start (GPU - Ollama inside compose with GPU)
```bash
# Start Ollama (GPU) and your app (CPU-by-default service)
docker compose --profile ollama-gpu up --build -d ollama
# Pull a model into Ollama container
docker exec -it ollama ollama pull llama3.1:8b
# Now run the app (uses host networking to reach localhost:11434 by default)
docker compose up --build ea-sa-generator
```

Generated Markdown documents will appear in `./out/`.
