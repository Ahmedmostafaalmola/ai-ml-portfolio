# Hotel Reservation Prediction Web App

**Level:** Advanced

## What this project does
A machine learning model for hotel booking cancellation, served with Flask. The user fills a form and gets a prediction on a web page.

## Data
Hotel reservations dataset used in the notebook.

## Tools
Python 3, Flask, Scikit-learn, Pandas, HTML/CSS, Jupyter Notebook

## What I did
- Trained the model and saved it in `SaveModels/`.
- Wrote `deployModel.py` with Flask routes.
- Built `home.html` and `result.html` for the form and the answer.
- Connected the form fields to the model input.

## How to run
```bash
pip install flask scikit-learn pandas
python deployModel.py
```
Then open `http://127.0.0.1:5000`.

## Results
| Split | Accuracy | F1 | Recall |
|-------|----------|----|--------|
| Training | 0.9470 | 0.9640 | 0.9426 |
| Test | 0.8600 | 0.9038 | 0.8748 |

The test numbers are the honest ones. The app returns a prediction in the browser.

## Next steps
Add input validation, nicer CSS, and a Dockerfile so it can be deployed.

---
Built while studying Data Science / AI. Feedback is welcome.
