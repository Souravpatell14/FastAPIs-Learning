# FastAPIs-Learning

![FastAPI CI](https://github.com/Souravpatell14/FastAPIs-Learning/actions/workflows/ci.yml/badge.svg)

Hands-on practice repository following **CampusX FastAPI** tutorials — covering FastAPI basics, Pydantic models/validators/computed fields, and an end-to-end **Insurance Premium Category Prediction** ML project served with FastAPI and Streamlit.

- **Live API:** https://insurance-ml-api-rm6s.onrender.com
- **Live Swagger Docs:** https://insurance-ml-api-rm6s.onrender.com/docs

## Repository Structure

```text
FastAPIs-Learning/
├── main.py                      # FastAPI basics & CRUD practice with patients.json
├── patients.json                # Sample patient records
├── Pydantic modal/              # Pydantic practice scripts
│   ├── 1_student_model.py
│   ├── 2_field_validator.py
│   ├── 3_model_validator.py
│   ├── 4_computed_field.py
│   ├── 5_nested_model.py
│   └── 6_serialization.py
├── insurance-ml-api/            # End-to-end ML Model Serving (FastAPI + Streamlit)
│   ├── train_model.py           # Generates toy dataset, trains Pipeline & saves model.pkl
│   ├── insurance.csv            # Generated 200-row sample dataset
│   ├── model.pkl                # Trained ColumnTransformer + RandomForestClassifier pipeline
│   ├── app.py                   # FastAPI backend (/predict with Pydantic @computed_field)
│   ├── frontend.py              # Streamlit web UI calling the FastAPI backend
│   ├── test_app.py              # Pytest API & feature-engineering tests
│   ├── Dockerfile               # Container config for FastAPI + model.pkl
│   ├── .dockerignore            # Keeps dev/cache files out of the image
│   ├── requirements-api.txt     # Lightweight backend-only dependencies for Docker
│   └── requirements.txt         # Full local dev + UI dependencies
└── render.yaml                  # Render Blueprint for one-click Docker CD deployment
```

## Run the Insurance Premium ML Project

```bash
# 1. Install dependencies
pip install -r insurance-ml-api/requirements.txt

# 2. (Optional) Re-train model.pkl
python insurance-ml-api/train_model.py

# 3. Start FastAPI backend (Terminal 1)
uvicorn app:app --app-dir insurance-ml-api --reload

# 4. Start Streamlit frontend (Terminal 2)
streamlit run insurance-ml-api/frontend.py

# 5. Run automated tests (same tests run on GitHub Actions CI)
pytest insurance-ml-api/test_app.py -v
```

- **FastAPI Swagger Docs:** `http://127.0.0.1:8000/docs`
- **Streamlit UI:** `http://localhost:8501`

## Run with Docker

```bash
docker build -t insurance-ml-api ./insurance-ml-api
docker run -p 8000:8000 insurance-ml-api
```

## CI/CD & Cloud Deployment (Render)

- **CI (GitHub Actions):** Every push to `main` runs `pytest` (`test` job) and then builds & smoke-tests the real Docker container (`docker-build` job).
- **CD (Render):** Connect this repo on [render.com](https://render.com) using **New + → Blueprint** (auto-reads `render.yaml`) or **New + → Web Service** (`Root Directory: insurance-ml-api`, `Runtime: Docker`, `Plan: Free`). Every future push to `main` auto-deploys the updated container.
- **Optional Streamlit Cloud:** Deploy `insurance-ml-api/frontend.py` and set the `API_URL` secret/env var to `https://insurance-ml-api-rm6s.onrender.com/predict`.

## API Example (`POST /predict`)

```json
{
  "age": 30,
  "weight": 65.0,
  "height": 1.7,
  "income_lpa": 10.0,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

Response:

```json
{
  "predicted_category": "Low"
}
```
