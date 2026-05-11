from flask import Flask, render_template, jsonify, send_file
import joblib
import json
import os
from utils.data_processing import *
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

if __name__ == '__main__':
    app.run(debug=True)