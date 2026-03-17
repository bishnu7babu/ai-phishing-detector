# AI Phishing URL Detector

## Overview

The **AI Phishing URL Detector** is a machine learning project that
identifies whether a given website URL is legitimate or malicious.
Phishing attacks are one of the most common cybersecurity threats where
attackers create fake websites to steal sensitive information such as
login credentials, banking details, and personal data.

This project uses **Natural Language Processing (NLP) techniques and
Machine Learning** to analyze URL patterns and classify them into
categories such as:

-   Benign (safe)
-   Phishing
-   Malware
-   Defacement

The system converts URLs into numerical features using **TF-IDF
vectorization** and trains a **Logistic Regression classifier** to
detect malicious patterns.

------------------------------------------------------------------------

## Features

-   Machine learning based phishing detection
-   TF-IDF based feature extraction for URL patterns
-   Logistic Regression classification model
-   Command Line Interface (CLI) tool for URL scanning
-   Model evaluation with accuracy and classification metrics

------------------------------------------------------------------------

## Technologies Used

-   Python
-   Pandas
-   NumPy
-   Scikit-learn
-   Joblib

------------------------------------------------------------------------

## Project Structure

ai-phishing-detector │ ├── train_model.py ├── detect.py ├──
malicious_phish.csv ├── phishing_model.pkl ├── vectorizer.pkl └──
README.md

------------------------------------------------------------------------

## Installation

Install the required dependencies:

pip install pandas scikit-learn numpy joblib

------------------------------------------------------------------------

## Training the Model

Run the training script to train the machine learning model:

python train_model.py

This will: - Train the Logistic Regression model - Evaluate the model
accuracy - Save the trained model and vectorizer

Saved files: - phishing_model.pkl - vectorizer.pkl

------------------------------------------------------------------------

## Detecting a URL

Use the CLI tool to analyze a URL:

python detect.py example-url.com

Example output:

Scanning URL: paypal-login-security.xyz\
Prediction: PHISHING

------------------------------------------------------------------------

## Machine Learning Pipeline

1.  Load labeled URL dataset
2.  Convert URLs into feature vectors using TF-IDF
3.  Split data into training and testing sets
4.  Train a Logistic Regression classifier
5.  Evaluate model performance
6.  Save the trained model
7.  Use the model for real-time URL prediction

------------------------------------------------------------------------

## Model Performance

Typical performance results:

-   Accuracy: \~95%
-   High precision and recall for phishing detection

Evaluation metrics include: - Accuracy - Precision - Recall - F1 Score -
Confusion Matrix

------------------------------------------------------------------------

## Limitations

Although the model performs well, it has several limitations:

1.  **Pattern Dependence** The model relies on textual patterns in URLs.
    Attackers may generate new patterns that the model has not seen
    before.

2.  **Dataset Dependency** The model's accuracy depends heavily on the
    quality and diversity of the dataset.

3.  **No Domain Reputation Analysis** The system does not analyze domain
    age, SSL certificates, or hosting information.

4.  **No Real-Time Threat Intelligence** The model does not integrate
    with external threat intelligence feeds.

5.  **Limited Feature Engineering** The current implementation uses
    TF-IDF features only and does not include handcrafted URL features
    such as:

    -   URL length
    -   number of special characters
    -   number of subdomains
    -   suspicious keywords

------------------------------------------------------------------------

## Future Improvements

Possible improvements include:

-   Adding advanced URL feature extraction
-   Using ensemble models such as Random Forest or XGBoost
-   Deploying the model as a REST API
-   Building a web interface for URL scanning
-   Creating a browser extension for real-time phishing detection

------------------------------------------------------------------------

## Use Case

This project demonstrates how machine learning can be used for
**cybersecurity applications**, particularly in detecting phishing
attacks automatically.

------------------------------------------------------------------------

## Author

Bishnu Babu\
AI & Cybersecurity Enthusiast
