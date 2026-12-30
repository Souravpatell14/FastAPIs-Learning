from pathlib import Path
import pickle
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

BASE_DIR = Path(__file__).resolve().parent

# 1. Sample (Toy) Dataset Generate Karna
np.random.seed(42)
n_samples = 200

tier_1_cities = [
    "Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"
]
tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam",
    "Coimbatore", "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur",
    "Raipur", "Amritsar", "Varanasi", "Agra", "Dehradun", "Mysore", "Jabalpur",
    "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik", "Allahabad", "Udaipur",
    "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode",
    "Warangal", "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol",
    "Siliguri"
]
tier_3_cities = ["Kanpur", "Meerut", "Muzaffarpur", "Darbhanga", "Rewa", "Satna", "Jhansi"]
all_cities = tier_1_cities + tier_2_cities[:10] + tier_3_cities

occupations = [
    "retired", "freelancer", "student", "government_job",
    "business_owner", "unemployed", "private_job"
]

df = pd.DataFrame({
    "age": np.random.randint(18, 75, n_samples),
    "weight": np.random.uniform(45, 110, n_samples).round(1),
    "height": np.random.uniform(1.50, 1.90, n_samples).round(2),
    "income_lpa": np.random.uniform(2, 40, n_samples).round(2),
    "smoker": np.random.choice([True, False], n_samples),
    "city": np.random.choice(all_cities, n_samples),
    "occupation": np.random.choice(occupations, n_samples),
})

# 2. Feature Engineering
df["bmi"] = (df["weight"] / (df["height"] ** 2)).round(2)


def get_age_group(age: int) -> str:
    if age < 25:
        return "young"
    elif age < 45:
        return "adult"
    elif age < 60:
        return "middle_aged"
    return "senior"


def get_lifestyle_risk(row: pd.Series) -> str:
    if row["smoker"] and row["bmi"] > 30:
        return "high"
    elif row["smoker"] or row["bmi"] > 27:
        return "medium"
    return "low"


def get_city_tier(city: str) -> int:
    normalized = city.strip().title()
    if normalized in tier_1_cities:
        return 1
    elif normalized in tier_2_cities:
        return 2
    return 3


df["age_group"] = df["age"].apply(get_age_group)
df["lifestyle_risk"] = df.apply(get_lifestyle_risk, axis=1)
df["city_tier"] = df["city"].apply(get_city_tier)


# Target Column (Low / Medium / High) simple rule se generate karna
def assign_premium(row: pd.Series) -> str:
    score = 0
    if row["age_group"] in ["middle_aged", "senior"]:
        score += 2
    if row["lifestyle_risk"] == "high":
        score += 3
    elif row["lifestyle_risk"] == "medium":
        score += 1
    if row["city_tier"] == 1:
        score += 1
    if score >= 4:
        return "High"
    elif score >= 2:
        return "Medium"
    return "Low"


df["insurance_premium_category"] = df.apply(assign_premium, axis=1)

# Dataset ko CSV mein save karna (reference ke liye)
csv_path = BASE_DIR / "insurance.csv"
df.to_csv(csv_path, index=False)
print(f"Dataset saved to {csv_path} ({len(df)} rows)")
print("Class distribution:")
print(df["insurance_premium_category"].value_counts().to_string())

# 3. Final 6 Features aur Target Select Karna
X = df[["bmi", "age_group", "lifestyle_risk", "city_tier", "income_lpa", "occupation"]]
y = df["insurance_premium_category"]

# 4. Preprocessing + Model Pipeline
categorical_features = ["age_group", "lifestyle_risk", "occupation", "city_tier"]
numeric_features = ["bmi", "income_lpa"]

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numeric_features),
    ]
)

pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(random_state=42)),
])

# 5. Train & Evaluate
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
pipeline.fit(X_train, y_train)
print("Model Accuracy:", round(pipeline.score(X_test, y_test), 2))

# 6. Model Save Karna (model.pkl)
model_path = BASE_DIR / "model.pkl"
with open(model_path, "wb") as f:
    pickle.dump(pipeline, f)

print(f"model.pkl successfully created at {model_path}!")
