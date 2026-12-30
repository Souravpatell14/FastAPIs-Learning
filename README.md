# FastAPIs-Learning

![FastAPI CI](https://github.com/Souravpatell14/FastAPIs-Learning/actions/workflows/ci.yml/badge.svg)

Hands-on practice repository following **CampusX FastAPI** tutorials — covering FastAPI basics, Pydantic models/validators/computed fields, and an end-to-end **Insurance Premium Category Prediction** ML project served with FastAPI and Streamlit.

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
└── insurance-ml-api/            # End-to-end ML Model Serving (FastAPI + Streamlit)
    ├── train_model.py           # Generates toy dataset, trains Pipeline & saves model.pkl
    ├── insurance.csv            # Generated 200-row sample dataset
    ├── model.pkl                # Trained ColumnTransformer + RandomForestClassifier pipeline
    ├── app.py                   # FastAPI backend (/predict with Pydantic @computed_field)
    ├── frontend.py              # Streamlit web UI calling the FastAPI backend
    ├── test_app.py              # Pytest API & feature-engineering tests
    └── requirements.txt         # Project dependencies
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
