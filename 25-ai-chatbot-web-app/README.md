# AI Chatbot Web App

**Level:** Advanced

## What this project does
A chatbot served with Flask. The user types a message on a web page, the trained model reads it and the bot answers.

## Data
`data.json` (intents and answers).

## Tools
Python 3, Flask, TensorFlow/Keras, NLTK, HTML/CSS

## What I did
- Trained the text classifier on the intents in `data.json`.
- Saved the model in `SaveModels/`.
- Wrote `deployModel.py` with Flask and a chat page in `templates/home.html`.
- Connected the front end to the model prediction.

## How to run
```bash
pip install flask tensorflow nltk
python deployModel.py
```
Then open `http://127.0.0.1:5000`.

## Results
The Flask app runs and answers the known messages from `data.json`.

The notebook has no saved accuracy. Add the training accuracy here after one clean run.

## Next steps
Add memory of the last messages, a fallback answer, and a screenshot of the chat in the README.

---
Built while studying Data Science / AI. Feedback is welcome.
