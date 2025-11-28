# House Price Predictor (FastAPI + Gradio)

This repository contains a minimal FastAPI app that loads a scikit-learn model and exposes a `/predict` endpoint. It also includes simple health and root endpoints.

Files of interest:

- `File/main.py` - FastAPI application
- `File/requirements.txt` - Python dependencies
- `File/house_model.pkl` - serialized model (joblib)

Quick local run:

1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r File\requirements.txt
python File\main.py
```

2. Test the predict endpoint

```powershell
curl -X POST "http://127.0.0.1:10000/predict" -H "Content-Type: application/json" -d '{"data":[8.3252,41.0,6.98,1.02,322.0,2.55,37.88,-122.23]}'
```

Push to GitHub (replace `<your-repo-url>`):

```powershell
git init
git add .
git commit -m "Initial commit - FastAPI house price predictor"
git branch -M main
git remote add origin https://github.com/akila-krishnasamy/house-price-api.git
git push -u origin main
```

Deploy on Render:

1. Create a new **Web Service** on Render and connect your GitHub repo.
2. Set the Start Command to:

```bash
uvicorn File.main:app --host=0.0.0.0 --port=10000
```

Notes:
- It's preferable to avoid committing large model files to Git. For production, store models in object storage or use artifacts.
- If you want, I can prepare a small `deploy/` script or GitHub Actions workflow to automate pushes.
