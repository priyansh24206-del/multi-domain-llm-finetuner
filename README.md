# Multi-Domain LLM Fine-Tuner

Production-oriented starter project for multi-domain LLM fine-tuning with:
- Multi-domain data pipeline
- Domain-aware training loop (LoRA-style workflow scaffold)
- Evaluation (BLEU, ROUGE-L, perplexity)
- FastAPI backend
- React frontend
- Docker and GitHub Actions CI

## Supported Domains
- finance
- healthcare
- legal
- ecommerce
- code

## Quickstart
```bash
chmod +x setup.sh
./setup.sh
source venv/bin/activate
python -m src.data_pipeline.download_datasets
python -m src.training.train --domain finance
python backend/app.py
```

Frontend:
```bash
cd frontend
npm install
npm start
```

## Project Layout
- `src/` core data/training/evaluation/inference modules
- `backend/` FastAPI app
- `frontend/` React app
- `tests/` Python tests
- `configs/` YAML config files
- `docker/` training/inference Dockerfiles
