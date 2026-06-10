# AI Helpdesk Chatbot

## Overview

AI Helpdesk Chatbot is a machine learning based chatbot that answers common employee questions using a predefined FAQ dataset.

## Features

* Question and Answer Chatbot
* FAQ Dataset Support
* Intent-Based Responses
* Fast Query Handling
* Flask Web Interface
* Easy Dataset Updates

## Technologies Used

* Python
* Flask
* Pandas
* Scikit-Learn
* Joblib

## Project Structure

Helpdesk_Chatbot/
├── dataset/
│ └── faq.csv
├── templates/
│ └── index.html
├── static/
├── app.py
├── train_model.py
├── chatbot_model.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md

## Workflow

1. Load FAQ dataset
2. Convert questions into vectors using TF-IDF
3. Train machine learning model
4. Save trained model and vectorizer
5. Accept user questions through web interface
6. Predict the most relevant answer

## Sample Questions

* What is office timing?
* How can I apply leave?
* Who is HR manager?
* How to reset password?
* Where is the office located?

## Future Enhancements

* Database Integration
* Voice-Based Chatbot
* Admin Dashboard
* Multi-Language Support

## Author

Malichi Divya Sri
