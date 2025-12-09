# Recipe-to-Aroma — Full-stack Starter

This is a starter full-stack project to predict aroma profiles from recipe text (ingredients + steps).
It includes:
- Backend: FastAPI + PyTorch + SentenceTransformers
- Frontend: React (Vite) + Tailwind + Chart.js + drag-and-drop
- Sample data and training script to bootstrap a toy model

## Quick start (local, dev)

1. Backend
   - cd backend/app
   - python -m venv .venv
   - source .venv/bin/activate
   - pip install -r requirements.txt
   - python train.py   # creates aroma_model.pt and labels.json (runs sentence-transformers download)
   - uvicorn main:app --reload --host 0.0.0.0 --port 8000

2. Frontend
   - cd frontend/web
   - npm install
   - npm run dev
   - Open http://localhost:5173

## Using Docker (optional)
- docker-compose up --build
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

## Where to get real datasets
- FlavorDB: https://cosylab.iiitd.edu.in/flavordb/  (ingredient → flavor molecules/odor descriptors)
- Kaggle recipe datasets: search "recipes" or "food-recipes" on Kaggle for large collections of recipes with ingredients and steps.
- Leffingwell aroma/odor databases (academic/licensed)
- Scientific literature mapping ingredients to odor-active compounds.

## Next steps to improve
- Collect a larger dataset by scraping recipes and mapping ingredient molecules via FlavorDB.
- Use ingredient-molecule linking to obtain continuous odor descriptors and fine-tune the model.
- Build user feedback loop to collect labeled aroma strengths for active learning.
