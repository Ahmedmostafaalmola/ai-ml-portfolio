# Bank Marketing: Will the Client Subscribe?

**Level:** Intermediate

## What this project does
A classification problem on a real marketing dataset. The goal is to predict if a client will subscribe to a term deposit.

## Data
`bank.csv`, `metadata.docx` (column descriptions).

## Tools
Python 3, Pandas, Scikit-learn, Seaborn

## What I did
- Read the column metadata first, then explored the data.
- Handled the class imbalance and encoded categorical columns.
- Trained and compared classifiers, then read the confusion matrix.
- Added `model.py`: a Pipeline with OneHotEncoder and a balanced Random Forest.

## How to run
Open `Bank Marketing.ipynb`, keep `bank.csv` next to it, run all cells.
The scores above come from the plain script:

```bash
pip install -r requirements.txt
python model.py
```


## Results
`python model.py` on `bank.csv` (11,162 rows, 80/20 split, stratified):

| Score | Value |
|-------|-------|
| Accuracy | 0.8558 |
| Precision | 0.8156 |
| Recall | 0.8989 |
| F1 | 0.8552 |

The baseline (always answer "no") is 0.5262. The model is far above the baseline,
and the recall of 0.899 means it finds almost 9 of every 10 clients who will subscribe.

## Next steps
Add XGBoost and compare it with the Random Forest. Report precision and recall for each class.

---
Built while studying Data Science / AI. Feedback is welcome.
