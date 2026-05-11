# Indonesia Disaster Intelligence Dashboard

A modern, interactive web dashboard for analyzing and predicting natural disasters in Indonesia from 2010-2024 using machine learning.

## Features

- **Landing Page**: Hero section with statistics and modern design
- **Dashboard**: Interactive charts, data table with filters, and search
- **Machine Learning**: Predictions for 2025 using Linear Regression
- **Analysis**: Data insights and trends
- **Responsive Design**: Mobile-friendly with dark mode

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML, TailwindCSS, JavaScript
- **Data**: Pandas, CSV
- **Visualization**: Plotly
- **ML**: Scikit-learn

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Train the machine learning model:
   ```bash
   python ml/train_model.py
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser to `http://127.0.0.1:5000`

## Project Structure

```
project/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── Dataset Benacana Alam Indonesia 2010 - 2024.csv
├── ml/
│   ├── train_model.py
│   ├── model_bencana.pkl
│   ├── scaler.pkl
│   ├── transformer.pkl
│   ├── label_encoder.pkl
│   ├── metrics.pkl
│   └── predictions_2025.pkl
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   └── analysis.html
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── dashboard.js
│   └── img/
└── utils/
    └── data_processing.py
```

## Notes

- No database required; all data from CSV
- No login system
- Machine learning models are pre-trained and saved
- Responsive design for all devices