"""Titanic - predict survival.

Usage:
    python model.py

Builds the features, trains Random Forest and prints accuracy, F1 and recall.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, classification_report)

DATA = "train.csv"
TARGET = "Survived"


def add_features(df):
    df = df.copy()
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
    df["IsAlone"] = (df["FamilySize"] == 1).astype(int)
    df["Title"] = df["Name"].str.extract(r",\s*([^.]+)\.", expand=False).str.strip()
    rare = df["Title"].value_counts()
    df["Title"] = df["Title"].where(df["Title"].map(rare) >= 10, "Rare")
    return df


def main():
    df = add_features(pd.read_csv(DATA))
    num = ["Pclass", "Age", "SibSp", "Parch", "Fare", "FamilySize", "IsAlone"]
    cat = ["Sex", "Embarked", "Title"]

    prep = ColumnTransformer([
        ("num", SimpleImputer(strategy="median"), num),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("oh", OneHotEncoder(handle_unknown="ignore"))]), cat),
    ])
    model = Pipeline([
        ("prep", prep),
        ("clf", RandomForestClassifier(n_estimators=300, max_depth=6,
                                       random_state=42, n_jobs=-1)),
    ])

    X = df[num + cat]
    y = df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    print("Rows:", len(df))
    print("Accuracy : %.4f" % accuracy_score(y_test, pred))
    print("Precision: %.4f" % precision_score(y_test, pred))
    print("Recall   : %.4f" % recall_score(y_test, pred))
    print("F1       : %.4f" % f1_score(y_test, pred))
    print("\n" + classification_report(y_test, pred))


if __name__ == "__main__":
    main()
