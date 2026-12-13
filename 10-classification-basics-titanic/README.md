# Titanic Survival + Tree and KNN Classifiers

**Level:** Beginner-Intermediate

## What this project does
Cleaned the Titanic dataset and trained several classifiers. Compared Decision Tree, Random Forest and KNN on the same split.

## Data
`train.csv` (Titanic), `Churn_Modelling.csv` sample, `Bank Marketing` sample.

## Tools
Python 3, Pandas, Scikit-learn, Matplotlib, Seaborn

## What I did
- Filled missing values and encoded text columns.
- Trained Decision Tree, Random Forest and KNN.
- Compared accuracy and confusion matrices.
- Tuned tree depth to reduce overfitting.
- Added `model.py`: a full Pipeline with the Title and FamilySize features and a Random Forest.

## How to run
Open `Titanic.ipynb` and run all cells. Keep `train.csv` in the same folder.
The scores above come from the plain script:

```bash
pip install -r requirements.txt
python model.py
```


## Results
`python model.py` on `train.csv` (891 rows, 80/20 split):

| Score | Value |
|-------|-------|
| Accuracy | 0.8324 |
| Precision | 0.8197 |
| Recall | 0.7246 |
| F1 | 0.7692 |

The notebook grid search reports 0.975 for one tuned setting (tree depth 4, 50 trees).
That number is higher because the test set is small. The script number is the safer one to quote.

## Next steps
Add feature engineering (family size, title from name) and a proper `train/test` pipeline with `ColumnTransformer`.

---
Built while studying Data Science / AI. Feedback is welcome.
