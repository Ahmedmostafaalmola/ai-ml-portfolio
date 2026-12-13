# Telco Customer Churn Prediction

**Level:** Intermediate

## What this project does
Predicts which telecom customers will leave. This is a business problem: keeping a customer is cheaper than finding a new one.

## Data
`Telco_customer_churn.xlsx`, `Churn_Modelling.csv`.

## Tools
Python 3, Pandas, Scikit-learn, Matplotlib, Seaborn

## What I did
- Cleaned the table and converted `Total Charges` to numeric.
- Encoded categorical columns and scaled numeric ones.
- Trained a classifier, then found a data leak in two columns and removed it.
- Looked at the features that push a customer to leave.

## How to run
```bash
pip install -r requirements.txt
python model.py
```

`Session_4.ipynb` now uses the same clean pipeline and keeps its outputs, so you can read it without running anything.

## Results
The first version reached test accuracy 0.909. That number was wrong.
The notebook kept `Churn Reason` and `Churn Score` as input columns.
Both columns are filled only after a customer leaves, so the model could read the answer.
That is data leakage.

Both the notebook and `model.py` now drop those columns and use class weights,
early stopping and a threshold tuned on a validation set.
Data: `Telco_customer_churn.xlsx`, 7,043 rows.
Scores move a little between runs because the network starts from random weights.
This is one run of `Session_4.ipynb`:

| Score | Value |
|-------|-------|
| Accuracy | 0.7672 |
| Precision | 0.5473 |
| Recall | 0.7112 |
| F1 | 0.6186 |
| ROC AUC | 0.8470 |

The baseline (always predict "stay") is 0.7346. So accuracy alone says little here.
The fair score is ROC AUC 0.847. The model catches 266 of the 374 customers who leave (71%).

## Comparison: neural network vs XGBoost
`compare_models.py` trains both models on the same rows, with the same split,
and scores them on the same test set. Each model gets its threshold from the validation part.

| Model | ROC AUC | Accuracy | Precision | Recall | F1 |
|-------|---------|----------|-----------|--------|----|
| Neural network (`model.py`), one run | 0.8444 | 0.7750 | 0.5616 | 0.6952 | 0.6213 |
| XGBoost (same score each run) | 0.8520 | 0.7779 | 0.5634 | 0.7246 | 0.6339 |

The neural network row is one run. The network starts from random weights,
so its scores move between runs. New runs gave ROC AUC 0.841 to 0.848.
So the XGBoost lead is +0.004 to +0.008 ROC AUC, not one fixed number.
The gap is small, so both models find about the same separation. XGBoost also
catches more customers who leave (72% vs 69-71%) at the same level of precision,
and it needs no feature scaling.

XGBoost used 108 trees before early stopping. Its strongest features are
`Contract`, `Internet Service` and `Payment Method` (electronic check).

Run the comparison with:
```bash
python compare_models.py
```

## Business summary: who to call first
XGBoost puts the contract type, the internet service type (fiber optic) and the
payment method (electronic check) at the top of the list. The table shows the churn
rate in each group, so a call list can be built from them.

| Group | Customers | Churn rate |
|-------|-----------|------------|
| Month-to-month contract | 3,875 | 42.7% |
| One year contract | 1,473 | 11.3% |
| Two year contract | 1,695 | 2.8% |
| Fiber optic internet | 3,096 | 41.9% |
| DSL internet | 2,421 | 19.0% |
| Electronic check payment | 2,365 | 45.3% |
| No online security | 3,498 | 41.8% |
| In the first 6 months | 1,481 | 52.9% |
| Month-to-month + fiber optic | 2,128 | 54.6% |
| **Month-to-month + fiber optic + electronic check** | **1,307** | **60.4%** |

The last group is the first to call. 1,307 customers, 19% of the base, and about
3 out of 5 leave. These customers are about 790 of the 1,870 customers who left
in the whole file, so this one group holds 42% of all the losses.

The call order:
1. Month-to-month customers with fiber optic and electronic check. 1,307 customers.
2. Any customer in the first six months. 1,481 customers, 53% leave.
3. Month-to-month customers with no online security. The service is cheap to add
   and the group churn rate is about 42%.

A call is worth it when the customer is still in the first year and pays by
check with no contract. A two-year customer who leaves is rare (2.8%), and the
same call there costs more than it saves.

Why the model and the rules give the same answer: XGBoost sorts every customer by
risk. The table shows the reason per group. Use the model score to order the list,
then use the contract, the service and the payment method to write the offer:
a contract change, autopay, or a security add-on.

## Next steps
Run the model on the monthly data to catch a customer before the last month.
Measure the saved rate of the calls that follow this list.

---
Built while studying Data Science / AI. Feedback is welcome.
