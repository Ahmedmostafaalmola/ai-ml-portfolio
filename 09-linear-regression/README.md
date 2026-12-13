# Linear Regression: House Prices and Salary Prediction

**Level:** Beginner-Intermediate

## What this project does
Two regression projects. One predicts house prices, the other predicts salary. Both show the full small ML loop: explore, split, train, evaluate.

## Data
`Houses.csv`, `Salary_dataset.csv`.

## Tools
Python 3, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Jupyter Notebook

## What I did
- Explored the data and checked correlations.
- Split train and test sets and scaled features.
- Trained Linear Regression, Polynomial Regression and SGDRegressor.
- Added `model.py`: a clean Pipeline with Linear Regression and Random Forest.

## How to run
Keep the CSV files next to the notebooks, then run all cells.
The scores above come from the plain script:

```bash
pip install -r requirements.txt
python model.py
```


## Results
`python model.py` on `Houses.csv` (1,460 rows, 80/20 split):

| Model | R2 | MAE | RMSE |
|-------|----|-----|------|
| Linear Regression | 0.8555 | 20,365 | 33,293 |
| Random Forest | 0.8837 | 18,057 | 29,861 |

The mean sale price is 180,921. So the Random Forest misses the price by about 10% on average.

## Next steps
Add cross validation, a residual plot, and one sentence on which model is better and why.

---
Built while studying Data Science / AI. Feedback is welcome.
