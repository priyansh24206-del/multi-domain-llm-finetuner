# Setup Guide (RTX 3060)

1. Install CUDA drivers and verify with `nvidia-smi`.
2. Clone repository and run `./setup.sh`.
3. Add environment values in `.env`.
4. Generate starter datasets:
   ```bash
   source venv/bin/activate
   python -m src.data_pipeline.download_datasets
   ```
5. Start API with `python backend/app.py`.
