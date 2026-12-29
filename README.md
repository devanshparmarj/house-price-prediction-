# 🏠 House Price Prediction System

An end-to-end machine learning app that estimates a house's selling price from its features. A **Streamlit** frontend sends your inputs to a **FastAPI** backend, which returns a prediction from a **Gradient Boosting** model trained on the Ames Housing dataset.

## 🚀 Live Demo

| Service | Link |
|---|---|
| Web app | [Open the app](https://house-price-prediction-frontend-3w45.onrender.com/) |
| Backend API | [API root](https://house-price-prediction-api-jyeo.onrender.com/) |
| API docs (Swagger) | [Try the API](https://house-price-prediction-api-jyeo.onrender.com/docs) |

> **Note:** On Render's free tier, idle services go to sleep, so the first request can take about a minute.

## 📊 Model Performance

| Metric | Score | Meaning |
|---|---:|---|
| R² | 0.912 | Explains about 91% of the variation in prices |
| MAE | 16,054.98 | Average prediction error, in US dollars |
| RMSE | 25,972.91 | Like MAE, but penalizes large errors more |

## ✨ Inputs

- **Size:** living area, basement area, lot area
- **Age:** year built, year remodelled
- **Rooms:** bedrooms, bathrooms
- **Quality and location:** kitchen quality, neighbourhood

## ⚙️ Architecture

```text
User → Streamlit frontend → FastAPI backend → ML pipeline → Predicted price
```

The pipeline covers missing value handling, feature scaling, categorical encoding and the regression model. It is saved with Joblib and loaded by the API.

## 🛠️ Tech Stack

| Area | Tools |
|---|---|
| Machine learning | Python, Pandas, NumPy, scikit-learn, Joblib |
| Backend | FastAPI, Pydantic, Uvicorn |
| Frontend | Streamlit, Requests |
| Tools and deployment | Git, GitHub, Google Colab, Render |

## 📂 Project Structure

```text
house-price-prediction-/
├── app/
│   └── main.py               # FastAPI backend
├── frontend/
│   ├── app.py                # Streamlit UI
│   ├── defaults.json
│   └── requirements.txt      # Frontend dependencies
├── models/
│   └── house_price_model.pkl # Trained pipeline
├── notebooks/
│   └── House_price_prediction.ipynb
├── requirements.txt          # Backend dependencies
└── README.md
```

## 💻 Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/devanshparmarj/house-price-prediction-.git
cd house-price-prediction-
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
pip install -r frontend/requirements.txt
```

**4. Start the backend**

```bash
uvicorn app.main:app --reload
```

The API runs at `http://127.0.0.1:8000`, with docs at `/docs`.

**5. Start the frontend** (in a second terminal, with the environment activated)

```bash
streamlit run frontend/app.py
```

## 🔗 API

`POST /predict` accepts the property features as JSON and returns the predicted price. See the [API docs](https://house-price-prediction-api-jyeo.onrender.com/docs) for the exact fields.

## 👨‍💻 Author

**Devansh Parmar**, B.Tech Computer Science and Engineering
GitHub: [@devanshparmarj](https://github.com/devanshparmarj)

## 🐳 Run with Docker

```bash
docker compose up --build
```

Then open http://localhost:8501.
