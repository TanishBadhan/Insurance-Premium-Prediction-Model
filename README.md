# Insurance Premium Prediction Model

A full-stack application that predicts an insurance premium category (`Low`, `Medium`, or `High`) based on user-provided personal, lifestyle, and financial information.

The project combines **FastAPI** for backend API development with **Streamlit** for the frontend, demonstrating request validation, feature engineering, model integration, and frontend-backend communication.

## Features

- **FastAPI Backend:** REST API with a `/predict` endpoint.
- **Pydantic Validation:** Validates incoming user data.
- **Computed Features:** Derives BMI, lifestyle risk, age group, and city tier.
- **Pre-trained ML Model:** Loads a serialized model using Python's `pickle` module to generate predictions.
- **Streamlit Frontend:** Interactive user interface for submitting input data and viewing predictions.
- **API Integration:** Connects the Streamlit frontend to the FastAPI backend using `requests`.
- **Dependency Management:** Uses `uv` for reproducible Python environment setup.
- **Continuous Integration:** GitHub Actions verifies dependency installation and imports on pushes and pull requests.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Programming language |
| FastAPI | Backend API |
| Pydantic | Data validation and computed fields |
| Pandas | Input data preparation |
| Scikit-learn | Model integration |
| Streamlit | Frontend interface |
| Requests | HTTP communication |
| uv | Dependency and environment management |
| GitHub Actions | Continuous integration |

## Project Structure

```text
Insurance-Premium-Prediction-Model/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .streamlit/
│   └── config.toml
│
├── screenshots/
│   ├── Insurance_Frontend_Excuted_Example.png
│   └── Insurance_frontend.png
│
├── src/
│   ├── __init__.py
│   ├── app.py
│   └── frontend.py
│
├── .gitignore
├── .python-version
├── README.md
├── model.pkl
├── pyproject.toml
└── uv.lock
```

## Application Screenshots

### Frontend Interface

![Insurance Frontend](screenshots/Insurance_frontend.png)

[View Frontend Screenshot](https://github.com/TanishBadhan/Insurance-Premium-Prediction-Model/blob/main/screenshots/Insurance_frontend.png)

### Prediction Example

![Insurance Prediction Example](screenshots/Insurance_Frontend_Excuted_Example.png)

[View Prediction Screenshot](https://github.com/TanishBadhan/Insurance-Premium-Prediction-Model/blob/main/screenshots/Insurance_Frontend_Excuted_Example.png)

## Application Workflow

1. The user enters personal, lifestyle, and financial information through the Streamlit interface.
2. Streamlit sends the input data to the FastAPI backend through an HTTP POST request.
3. Pydantic validates the incoming data.
4. The backend derives additional features, including BMI, age group, lifestyle risk, and city tier.
5. Pandas organizes the derived features into a DataFrame.
6. The pre-trained model generates a prediction.
7. FastAPI returns the predicted category as a JSON response.
8. Streamlit displays the result to the user.

## API Reference

### `POST /predict`

Accepts user information and returns a predicted insurance premium category.

**Example request:**

```json
{
  "age": 25,
  "weight": 70,
  "height": 1.75,
  "income_lpa": 8,
  "smoker": false,
  "city": "Chandigarh",
  "occupation": "Engineer"
}
```

**Example response:**

```json
{
  "predicted_category": "Low"
}
```

The response above is illustrative; actual predictions depend on the supplied input and model.

### Interactive API Documentation

Once the backend is running, access:

`http://localhost:8000/docs`

## Installation and Setup

### Prerequisites

- Python 3.13
- Git
- uv

### 1. Clone the repository

```bash
git clone https://github.com/TanishBadhan/Insurance-Premium-Prediction-Model.git
cd Insurance-Premium-Prediction-Model
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Start the FastAPI backend

Open a terminal in the project directory and run:

```bash
uv run fastapi dev src/app.py
```

The backend will be available at:

`http://localhost:8000`

### 4. Start the Streamlit frontend

Open a separate terminal in the project directory and run:

```bash
uv run streamlit run src/frontend.py
```

The frontend will be available at:

`http://localhost:8501`

**Important:** Keep the FastAPI backend running while using the Streamlit frontend.

## Continuous Integration

This project uses GitHub Actions for continuous integration.

The workflow runs automatically on pushes and pull requests targeting the `main` branch.

It performs the following checks:

- Checks out the repository.
- Sets up Python 3.13.
- Installs uv.
- Installs dependencies using the committed lockfile.
- Verifies that the required application dependencies can be imported.

[![CI](https://github.com/TanishBadhan/Insurance-Premium-Prediction-Model/actions/workflows/ci.yml/badge.svg)](https://github.com/TanishBadhan/Insurance-Premium-Prediction-Model/actions/workflows/ci.yml)

## Project Scope

The project uses an existing pre-trained model (`model.pkl`). The model was not trained as part of this project.

The primary focus is on understanding and implementing backend development with FastAPI, request validation with Pydantic, feature derivation, loading a serialized model, and integrating a frontend with a REST API.

## Disclaimer

This project is intended for educational and demonstration purposes only. The predicted categories (`Low`, `Medium`, and `High`) are model outputs and should not be interpreted as actual insurance quotations, guaranteed premium estimates, or real-world underwriting decisions.