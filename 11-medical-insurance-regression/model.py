"""Medical Insurance - predict charges.

Usage:
    python model.py

Compares Linear Regression and Random Forest with R2, MAE and RMSE.
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

DATA = "insurance.csv"
TARGET = "charges"


def build(kind):
    prep = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["sex", "smoker", "region"]),
        ("num", StandardScaler(), ["age", "bmi", "children"]),
    ])
    clf = LinearRegression() if kind == "linear" else RandomForestRegressor(
        n_estimators=300, random_state=42, n_jobs=-1)
    return Pipeline([("prep", prep), ("model", clf)])


def main():
    df = pd.read_csv(DATA)
    X, y = df.drop(columns=[TARGET]), df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    print("Rows:", len(df))
    for kind in ("linear", "random_forest"):
        model = build(kind).fit(X_train, y_train)
        pred = model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, pred))
        print("\n%s" % kind)
        print("  R2  : %.4f" % r2_score(y_test, pred))
        print("  MAE : %.2f" % mean_absolute_error(y_test, pred))
        print("  RMSE: %.2f" % rmse)

    print("\nMean charge in the data: %.2f" % y.mean())


if __name__ == "__main__":
    main()
