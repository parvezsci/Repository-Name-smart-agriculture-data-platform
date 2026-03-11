# Smart Agriculture Data Platform 

An AI-powered platform that analyzes soil parameters and recommends the most suitable crop using Machine Learning.

#Project Overview

This system helps farmers and agricultural researchers analyze soil data and get crop recommendations based on machine learning models.

The platform includes:

* Soil analysis
* Crop recommendation
* Yield prediction
* Data visualization dashboard
* REST API backend

## Features

### 1. Crop Recommendation

Predicts the best crop based on soil nutrients and environmental conditions.

Inputs:

* Nitrogen (N)
* Phosphorus (P)
* Potassium (K)
* Temperature
* Humidity
* pH
* Rainfall

### 2. Soil Analysis

Analyzes soil nutrient levels and classifies soil type.

### 3. Machine Learning Model

Random Forest model trained on agricultural dataset.

### 4. FastAPI Backend

Provides REST APIs for predictions.

API endpoints:

* `/recommend-crop`
* `/soil-analysis`

### 5. Dashboard

Interactive dashboard built using Streamlit.

Features:

* Crop recommendation testing
* Dataset visualization
* Interactive charts

Charts included:

* Crop distribution
* Rainfall vs temperature
* Soil nutrient analysis

## Tech Stack

Python
FastAPI
Scikit-learn
Pandas
Plotly
Streamlit

## Project Structure

smart-agriculture-platform
│
├── api
├── models
├── ml
├── utils
├── dashboard
├── data
└── README.md

## How to Run the Project

### Run Backend

uvicorn api.main:app --reload

Open API docs:

http://127.0.0.1:8000/docs

### Run Dashboard

streamlit run dashboard/dashboard.py

Dashboard will open at:

http://localhost:8501

## Author

Parvej Sheikh
