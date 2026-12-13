# LLM Chatbot Notebook

**Level:** Advanced

## What this project does
Builds a chatbot on top of a large language model, with a conversation loop and prompt control.

## Data
Chatbot data in `data.json` (Chatbot folder).

## Tools
Python 3, Hugging Face Transformers, PyTorch, LangChain basics

## What I did
- Loaded an LLM and set the generation parameters.
- Kept the chat history and sent it back with each new question.
- Tested the answer quality and the failure cases.

## How to run
Run `Session_NLP_LLM_chatbot.ipynb`. A GPU is recommended.

## Results
The Gradio demo started and returned a public link. The chain answered the sample question about AMIT Learning.

There is no numeric score, because this is a generative model. Judge it on the answers.

## Next steps
Add a retrieval step (RAG) over your own notes, and a simple UI with Gradio.

---
Built while studying Data Science / AI. Feedback is welcome.
