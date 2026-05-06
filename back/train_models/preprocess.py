import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline


# Charger les données
def load_raw_data():
    base_dir = os.path.dirname(__file__)
    file_path = os.path.join(base_dir, "..", "input_data", "predictive_maintenance_v3.csv")
    
    df = pd.read_csv(file_path)
    return df


# Séparer X / y (avec nettoyage IMPORTANT)
def split_features_target(df):
    target = "failure_within_24h"
    
    # Suppression colonnes problématiques (data leakage + inutiles)
    drop_cols = [
        "failure_within_24h",
        "timestamp",
        "machine_id",
        "failure_type",
        "estimated_repair_cost",  # fuite directe
        "rul_hours"               # info future
    ]
    
    X = df.drop(columns=drop_cols)
    y = df[target]
    
    return X, y


# Identifier colonnes
def get_columns(X):
    num_cols = X.select_dtypes(include=["int64", "float64"]).columns
    cat_cols = ["operating_mode", "machine_type"]
    
    return num_cols, cat_cols


# Preprocessing (gestion NaN + scaling + encoding)
def build_preprocessor(num_cols, cat_cols):
    
    num_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])
    
    cat_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])
    
    preprocessor = ColumnTransformer([
        ("num", num_pipeline, num_cols),
        ("cat", cat_pipeline, cat_cols)
    ])
    
    return preprocessor


# Train / Test split
def split_data(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )
    
    return X_train, X_test, y_train, y_test


# Fonction principale
def prepare_data():
    df = load_raw_data()
    
    X, y = split_features_target(df)
    
    num_cols, cat_cols = get_columns(X)
    
    preprocessor = build_preprocessor(num_cols, cat_cols)
    
    X_train, X_test, y_train, y_test = split_data(X, y)
    
    return X_train, X_test, y_train, y_test, preprocessor


# Test affichage
if __name__ == "__main__":
    X_train, X_test, y_train, y_test, preprocessor = prepare_data()

    print("\nAperçu X_train :")
    print(X_train.head())

    print("\nColonnes utilisées :")
    print(X_train.columns.tolist())

    print("\nDimensions :")
    print("X_train:", X_train.shape)
    print("X_test:", X_test.shape)

    print("\nRépartition des classes :")
    print(y_train.value_counts(normalize=True))