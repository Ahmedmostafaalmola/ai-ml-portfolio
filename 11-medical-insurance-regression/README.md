# Medical Insurance Cost Prediction

**Level:** Intermediate

## What this project does
Predicts insurance charges from age, sex, BMI, children, smoker and region.

## Data
`insurance.csv`

## Tools
Python 3, Pandas, Scikit-learn, Matplotlib, Seaborn

## What I did
- Explored the data and found smoking is the strongest factor.
- Encoded categorical columns.
- Trained a Linear Regression model and checked the error.
- Added `model.py`: a Pipeline with encoding, scaling, Linear Regression and Random Forest.

## How to run
```bash
jupyter notebook
```
Open `Medical Insurance.ipynb` and run all cells.
The scores above come from the plain script:

```bash
pip install -r requirements.txt
python model.py
```


## Results
`python model.py` on `insurance.csv` (1,338 rows, 80/20 split):

| Model | R2 | MAE | RMSE |
|-------|----|-----|------|
| Linear Regression | 0.7836 | 4,181 | 5,796 |
| Random Forest | 0.8627 | 2,523 | 4,617 |

The mean charge is 13,270. The Random Forest misses by about 2,500 on average, which is under 20%.

## Next steps
Try Random Forest and compare. Add a small script that predicts for one new person from the command line.

---
Built while studying Data Science / AI. Feedback is welcome.
