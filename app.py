from flask import Flask, render_template, jsonify, send_file, request
import joblib
import json
import os
from utils.data_processing import *
from utils.prediction_details import (
    get_prediction_pipeline_steps,
    get_algorithm_explanation,
    get_metrics_explanation,
    get_preprocessing_details,
    get_prediction_confidence_factors,
    get_limitations_and_recommendations
)
import plotly.graph_objects as go
import plotly.express as px

app = Flask(__name__)

# Load data
data = load_data()
data_clean = clean_data(data)
data_melt = reshape_data(data_clean)
total_per_year = get_total_per_year(data_melt)
total_per_type = get_total_per_type(data_melt)
stats = get_stats(data_melt)

# Load ML metrics
metrics = joblib.load('ml/metrics.pkl')
predictions_2025 = joblib.load('ml/predictions_2025.pkl')

stats['prediksi_2025'] = metrics['pred_2025']

# Generate charts
def create_line_chart():
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=total_per_year['Tahun'], y=total_per_year['Jumlah'], mode='lines+markers', name='Total Bencana'))
    fig.update_layout(
        title='Total Bencana per Tahun',
        xaxis_title='Tahun',
        yaxis_title='Jumlah Bencana',
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    return fig.to_html(full_html=False)

def create_pie_chart():
    fig = px.pie(total_per_type, values='Jumlah', names='JENIS BENCANA', title='Distribusi Jenis Bencana')
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    return fig.to_html(full_html=False)

def create_bar_chart():
    top_types = total_per_type.sort_values('Jumlah', ascending=False).head(5)
    fig = px.bar(top_types, x='JENIS BENCANA', y='Jumlah', title='Bencana Terbanyak')
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    return fig.to_html(full_html=False)

def create_box_chart():
    fig = px.box(data_melt, x='Tahun', y='Jumlah', title='Distribusi Bencana per Tahun')
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    return fig.to_html(full_html=False)

# Routes
@app.route('/')
def index():
    return render_template('index.html', stats=stats)

@app.route('/dashboard')
def dashboard():
    line_chart = create_line_chart()
    pie_chart = create_pie_chart()
    bar_chart = create_bar_chart()
    box_chart = create_box_chart()
    data_json = data_melt.to_json(orient='records')
    return render_template('dashboard.html',
                         line_chart=line_chart,
                         pie_chart=pie_chart,
                         bar_chart=bar_chart,
                         box_chart=box_chart,
                         data_json=data_json)

@app.route('/analysis')
def analysis():
    # Simple insights
    total_bencana = stats['total_bencana']
    tahun_data = stats['tahun_data']
    bencana_dominan = metrics['bencana_dominan']
    pred_2025 = metrics['pred_2025']
    r2 = metrics['r2']
    r2_percentage = max(0, round(r2 * 100))
    mse = metrics['mse']

    # Trend: compare 2010 and 2024
    tahun_2010 = total_per_year[total_per_year['Tahun'] == 2010]['Jumlah'].values[0]
    tahun_2024 = total_per_year[total_per_year['Tahun'] == 2024]['Jumlah'].values[0]
    trend = "meningkat" if tahun_2024 > tahun_2010 else "menurun"

    # Most dangerous year
    most_dangerous_year = total_per_year.loc[total_per_year['Jumlah'].idxmax()]['Tahun']

    insights = {
        'total_bencana': total_bencana,
        'tahun_data': tahun_data,
        'bencana_dominan': bencana_dominan,
        'pred_2025': pred_2025,
        'trend': trend,
        'r2': r2,
        'mse': mse,
        'most_dangerous_year': int(most_dangerous_year),
        'r2_percentage': r2_percentage
    }

    return render_template('analysis.html', insights=insights)

@app.route('/download/csv')
def download_csv():
    """Download the processed disaster data as CSV."""
    # Create a temporary CSV from data_melt
    import io
    output = io.StringIO()
    data_melt.to_csv(output, index=False)
    output.seek(0)

    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name='indonesia_disaster_data.csv'
    )

# ============================================================================
# PREDICTION DETAILS ROUTES & APIs
# ============================================================================

@app.route('/prediction-details')
def prediction_details():
    """Halaman lengkap penjelasan proses prediksi AI"""
    # Get insights data like analysis page
    total_bencana = stats['total_bencana']
    tahun_data = stats['tahun_data']
    bencana_dominan = metrics['bencana_dominan']
    pred_2025 = metrics['pred_2025']
    r2 = metrics['r2']
    mse = metrics['mse']

    # Trend: compare 2010 and 2024
    tahun_2010 = total_per_year[total_per_year['Tahun'] == 2010]['Jumlah'].values[0]
    tahun_2024 = total_per_year[total_per_year['Tahun'] == 2024]['Jumlah'].values[0]
    trend = "meningkat" if tahun_2024 > tahun_2010 else "menurun"

    # Most dangerous year
    most_dangerous_year = total_per_year.loc[total_per_year['Jumlah'].idxmax()]['Tahun']

    insights = {
        'total_bencana': total_bencana,
        'tahun_data': tahun_data,
        'bencana_dominan': bencana_dominan,
        'pred_2025': pred_2025,
        'trend': trend,
        'r2': r2,
        'mse': mse,
        'most_dangerous_year': int(most_dangerous_year)
    }

    return render_template('prediction_details.html', insights=insights)

@app.route('/api/prediction-pipeline')
def api_prediction_pipeline():
    """API untuk mendapatkan detail tahapan pipeline prediksi"""
    try:
        steps = get_prediction_pipeline_steps()
        return jsonify({
            'status': 'success',
            'data': steps
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/algorithm-explanation')
def api_algorithm():
    """API untuk mendapatkan penjelasan algoritma Linear Regression"""
    try:
        simplified = request.args.get('simplified', 'false').lower() == 'true'
        algo = get_algorithm_explanation(simplified=simplified)
        return jsonify({
            'status': 'success',
            'data': algo
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/metrics-explanation')
def api_metrics():
    """API untuk mendapatkan penjelasan metrik evaluasi model"""
    try:
        metrics_explain = get_metrics_explanation()
        return jsonify({
            'status': 'success',
            'data': metrics_explain,
            'actual_metrics': {
                'r2_score': float(metrics['r2']),
                'mse': float(metrics['mse']),
                'bencana_dominan': metrics['bencana_dominan'],
                'pred_2025': int(metrics['pred_2025'])
            }
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/preprocessing-details')
def api_preprocessing():
    """API untuk mendapatkan detail proses preprocessing"""
    try:
        preprocessing = get_preprocessing_details()
        return jsonify({
            'status': 'success',
            'data': preprocessing
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/confidence-factors')
def api_confidence():
    """API untuk mendapatkan faktor-faktor yang mempengaruhi confidence"""
    try:
        confidence = get_prediction_confidence_factors()
        return jsonify({
            'status': 'success',
            'data': confidence,
            'model_performance': {
                'r2': float(metrics['r2']),
                'mse': float(metrics['mse']),
                'cv_mean': float(metrics.get('cv_mean', 0.8)),
                'data_points': len(total_per_year)
            }
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/limitations-recommendations')
def api_limitations():
    """API untuk mendapatkan limitations dan recommendations"""
    try:
        limitations = get_limitations_and_recommendations()
        return jsonify({
            'status': 'success',
            'data': limitations
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/prediction-summary')
def api_prediction_summary():
    """API untuk mendapatkan ringkasan prediksi dan metrik model"""
    try:
        summary = {
            'prediction_2025': int(metrics['pred_2025']),
            'model_type': 'Linear Regression',
            'training_data_years': 15,
            'data_points': len(total_per_year),
            'metrics': {
                'r2_score': float(metrics['r2']),
                'mse': float(metrics['mse']),
                'rmse': float(metrics['mse'] ** 0.5)
            },
            'data_range': {
                'start_year': int(min(total_per_year['Tahun'])),
                'end_year': int(max(total_per_year['Tahun'])),
                'total_disasters': int(stats['total_bencana'])
            },
            'top_disaster_type': metrics['bencana_dominan'],
            'confidence_level': 'Medium' if float(metrics['r2']) > 0.7 else 'Low'
        }
        
        return jsonify({
            'status': 'success',
            'data': summary
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True)