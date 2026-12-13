"""House Prices - predict SalePrice.

Usage:
    python model.py

Uses the main numeric and easy categorical columns with a Pipeline.
Prints R2, MAE and RMSE for Linear Regression and Random Forest.
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

DATA = "Houses.csv"
TARGET = "SalePrice"

NUM = ["OverallQual", "GrLivArea", "GarageCars", "GarageArea", "TotalBsmtSF",
       "1stFlrSF", "YearBuilt", "YearRemodAdd", "FullBath", "TotRmsAbvGrd",
       "Fireplaces", "LotArea"]
CAT = ["Neighborhood", "MSZoning", "BldgType", "KitchenQual", "ExterQual",
       "CentralAir", "SaleCondition"]


def build(kind):
    prep = ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("sc", StandardScaler())]), NUM),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("oh", OneHotEncoder(handle_unknown="ignore"))]), CAT),
    ])
    reg = LinearRegression() if kind == "linear" else RandomForestRegressor(
        n_estimators=300, random_state=42, n_jobs=-1)
    return Pipeline([("prep", prep), ("model", reg)])


def main():
    df = pd.read_csv(DATA)
    X, y = df[NUM + CAT], df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    print("Rows:", len(df))
    for kind in ("linear", "random_forest"):
        model = build(kind).fit(X_train, y_train)
        pred = model.predict(X_test)
        print("\n%s" % kind)
        print("  R2  : %.4f" % r2_score(y_test, pred))
        print("  MAE : %.0f" % mean_absolute_error(y_test, pred))
        print("  RMSE: %.0f" % np.sqrt(mean_squared_error(y_test, pred)))

    print("\nMean SalePrice: %.0f" % y.mean())


if __name__ == "__main__":
    main()
