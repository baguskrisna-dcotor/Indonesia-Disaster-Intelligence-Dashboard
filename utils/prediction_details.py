"""
Utility functions untuk mendapatkan detail penjelasan prediksi AI.
Module ini menyediakan fungsi-fungsi untuk mengekstrak informasi detail
dari proses prediksi dan mengkonversinya menjadi format yang mudah dipahami.
"""

import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import json


def get_prediction_pipeline_steps():
    """
    Mengembalikan langkah-langkah pipeline prediksi dalam format detail.
    
    Returns:
        list: Daftar langkah-langkah dengan penjelasan detail
    """
    steps = [
        {
            'id': 1,
            'name': 'Data Collection',
            'description': 'Mengumpulkan data bencana dari 2010-2024',
            'details': [
                'Total tahun: 15 tahun',
                'Total bencana tercatat: 24,000+ kejadian',
                'Jenis bencana: 16 kategori',
            ],
            'input': 'CSV raw file',
            'output': 'Loaded DataFrame'
        },
        {
            'id': 2,
            'name': 'Data Cleaning',
            'description': 'Membersihkan dan memvalidasi data',
            'details': [
                'Menghapus kolom "_id" (tidak relevan)',
                'Menghapus baris duplikat',
                'Validasi tipe data',
                'Pengecekan missing values'
            ],
            'input': 'Raw DataFrame',
            'output': 'Clean DataFrame'
        },
        {
            'id': 3,
            'name': 'Data Reshaping',
            'description': 'Mengubah format data dari wide ke long',
            'details': [
                'Sebelum: Banyak kolom (satu kolom per tahun)',
                'Sesudah: Banyak baris (satu baris per tahun-jenis)',
                'Alasan: Format lebih cocok untuk ML dan time series'
            ],
            'input': 'Clean wide DataFrame',
            'output': 'Melted DataFrame'
        },
        {
            'id': 4,
            'name': 'Label Encoding',
            'description': 'Mengkonversi kategori teks menjadi angka',
            'details': [
                'Jenis Bencana (teks) → Encoded Value (angka)',
                'Contoh: Banjir=0, Gempa=1, Longsor=2, dst',
                'Alasan: ML model hanya bisa bekerja dengan angka'
            ],
            'input': 'Melted DataFrame dengan text categories',
            'output': 'DataFrame dengan encoded values'
        },
        {
            'id': 5,
            'name': 'Data Aggregation',
            'description': 'Menggabungkan semua jenis bencana per tahun',
            'details': [
                'Menghitung total bencana per tahun',
                'Group by tahun dan sum',
                'Hasil: 15 data points (satu per tahun)'
            ],
            'input': 'Encoded DataFrame',
            'output': 'Aggregated time series data'
        },
        {
            'id': 6,
            'name': 'Outlier Handling',
            'description': 'Menangani nilai-nilai ekstrem menggunakan QuantileTransformer',
            'details': [
                'Menggunakan QuantileTransformer',
                'Transformasi ke distribusi normal',
                'Alasan: Membantu model Linear Regression lebih akurat'
            ],
            'input': 'Aggregated time series',
            'output': 'Normalized time series'
        },
        {
            'id': 7,
            'name': 'Feature Engineering',
            'description': 'Mempersiapkan X (features) dan y (target)',
            'details': [
                'X (Input): Tahun (2010-2024)',
                'y (Output): Jumlah bencana yang dinormalisasi',
                'Total samples: 15'
            ],
            'input': 'Normalized data',
            'output': 'Feature matrix X and target vector y'
        },
        {
            'id': 8,
            'name': 'Train-Test Split',
            'description': 'Membagi data untuk training dan testing',
            'details': [
                'Training set: 80% (12 tahun)',
                'Test set: 20% (3 tahun)',
                'Random state: 42 (untuk reproducibility)',
                'Alasan: Menguji generalisasi model'
            ],
            'input': 'Feature matrix and target vector',
            'output': 'X_train, X_test, y_train, y_test'
        },
        {
            'id': 9,
            'name': 'Feature Scaling',
            'description': 'Normalisasi skala fitur menggunakan StandardScaler',
            'details': [
                'Original Tahun: 2010, 2011, 2012, ...',
                'Scaled Tahun: -1.5, -1.2, -0.9, ...',
                'Alasan: Memastikan semua feature pada skala yang sama'
            ],
            'input': 'Train-test split data',
            'output': 'Scaled X_train and X_test'
        },
        {
            'id': 10,
            'name': 'Model Training',
            'description': 'Melatih Linear Regression model',
            'details': [
                'Algoritma: Linear Regression',
                'Formula: y = mx + b',
                'Model belajar menemukan m (slope) dan b (intercept) terbaik',
                'Alasan: Sederhana, cepat, dan mudah diinterpretasi'
            ],
            'input': 'Scaled X_train and y_train',
            'output': 'Trained model dengan m dan b'
        },
        {
            'id': 11,
            'name': 'Model Evaluation',
            'description': 'Mengevaluasi performa model',
            'details': [
                'Prediksi pada test set',
                'Hitung R² Score (seberapa baik model menjelaskan data)',
                'Hitung MSE (rata-rata error kuadrat)',
                'Hitung Cross-Validation Score (5-fold CV)'
            ],
            'input': 'Trained model and test data',
            'output': 'R², MSE, CV scores'
        },
        {
            'id': 12,
            'name': 'Future Prediction',
            'description': 'Memprediksi jumlah bencana di tahun 2025',
            'details': [
                'Input: Tahun 2025',
                'Normalize tahun menggunakan scaler yang sama',
                'Masukkan ke model: y = mx + b',
                'Inverse transform untuk mendapatkan nilai original scale'
            ],
            'input': 'Trained model, scaler, dan tahun 2025',
            'output': 'Prediksi jumlah bencana 2025'
        }
    ]
    return steps


def get_algorithm_explanation(simplified=False):
    """
    Mengembalikan penjelasan detail tentang Linear Regression algorithm.
    
    Args:
        simplified (bool): Jika True, return penjelasan sederhana
        
    Returns:
        dict: Penjelasan algoritma
    """
    
    if simplified:
        return {
            'name': 'Linear Regression',
            'simple_explanation': 'Mencari garis lurus terbaik yang melalui titik-titik data',
            'formula': 'y = mx + b',
            'components': {
                'y': 'Jumlah bencana yang diprediksi',
                'x': 'Tahun',
                'm': 'Slope (kemiringan garis) - seberapa cepat bencana meningkat/menurun',
                'b': 'Intercept - nilai y ketika x=0'
            },
            'visual': '''
Jumlah Bencana
│
│     • (2024, 1800)
│    /
│   / ← Garis prediksi (y = mx + b)
│  /
│ /  • (2010, 1500)
│
└─────────────────── Tahun
            '''
        }
    
    detailed = {
        'name': 'Linear Regression',
        'formula': 'y = mx + b',
        'mathematical_formula': 'ŷ = β₀ + β₁x',
        'components': {
            'y': 'Nilai yang diprediksi (dependent variable / target)',
            'x': 'Variabel input (independent variable / feature)',
            'm or β₁': 'Slope - seberapa banyak y berubah untuk setiap unit x',
            'b or β₀': 'Y-intercept - nilai y ketika x=0'
        },
        'objective': 'Menemukan nilai m dan b yang meminimalkan Sum of Squared Errors (SSE)',
        'sse_formula': 'SSE = Σ(y_actual - y_predicted)²',
        'advantages': [
            'Sederhana dan mudah diinterpretasi',
            'Cepat dalam training',
            'Cocok untuk data time series sederhana',
            'Hasil model dapat dijelaskan secara intuitif',
            'Computational efficiency rendah'
        ],
        'disadvantages': [
            'Hanya menangkap hubungan linear',
            'Tidak bisa menangkap pola kompleks non-linear',
            'Sensitif terhadap outlier',
            'Asumsi independensi antar observasi',
            'Tidak cocok untuk data dengan high dimensionality'
        ],
        'when_to_use': [
            'Ketika hubungan antara variables terlihat linear',
            'Ketika interpretability lebih penting dari akurasi',
            'Ketika data relatif sedikit',
            'Untuk baseline model',
            'Untuk exploratory data analysis'
        ]
    }
    
    return detailed


def get_metrics_explanation():
    """
    Mengembalikan penjelasan detail tentang metrik evaluasi model.
    
    Returns:
        dict: Penjelasan metrik dengan contoh
    """
    return {
        'R2_Score': {
            'name': 'R² Score (Coefficient of Determination)',
            'description': 'Seberapa baik model menjelaskan variasi data',
            'formula': 'R² = 1 - (SS_residual / SS_total)',
            'components': {
                'SS_residual': 'Sum of Squared Residuals = Σ(y_actual - y_predicted)²',
                'SS_total': 'Total Sum of Squares = Σ(y_actual - y_mean)²'
            },
            'interpretation': {
                '1.0': 'Model sempurna - prediksi 100% akurat',
                '0.8-0.99': 'Model sangat baik - menjelaskan 80-99% variasi',
                '0.5-0.79': 'Model cukup baik - menjelaskan 50-79% variasi',
                '0.2-0.49': 'Model biasa - menjelaskan 20-49% variasi',
                '0.0-0.19': 'Model lemah - menjelaskan <20% variasi',
                '<0.0': 'Model tidak berguna - lebih buruk dari mean baseline'
            },
            'example': {
                'value': 0.87,
                'meaning': 'Model menjelaskan 87% dari variasi data bencana',
                'implication': '13% sisanya adalah faktor lain yang tidak tercakup oleh model'
            }
        },
        'MSE': {
            'name': 'Mean Squared Error (MSE)',
            'description': 'Rata-rata kuadrat dari error (selisih prediksi dengan aktual)',
            'formula': 'MSE = Σ(y_actual - y_predicted)² / n',
            'components': {
                'n': 'Jumlah data points dalam test set'
            },
            'interpretation': 'MSE lebih kecil = model lebih baik',
            'characteristics': [
                'Adalah skala besar (karena dikuadratkan)',
                'Peka terhadap outlier (error besar dikuadratkan jadi lebih besar)',
                'Satuan = satuan y² (tidak intuitif)'
            ],
            'rmse': {
                'formula': 'RMSE = √MSE',
                'benefit': 'Memiliki satuan yang sama dengan y (lebih intuitif)'
            },
            'example': {
                'mse': 0.25,
                'rmse': 0.5,
                'meaning': 'Rata-rata error dalam prediksi adalah ±0.5 (dalam skala normalized)'
            }
        },
        'Cross_Validation': {
            'name': 'Cross-Validation Score',
            'description': 'Memastikan model generalize dengan baik ke data yang belum pernah dilihat',
            'method': 'K-Fold Cross-Validation (dalam project ini: 5-fold)',
            'process': '''
1. Bagi data menjadi k (5) bagian yang sama
2. Untuk setiap fold:
   - Gunakan fold tersebut sebagai test set
   - Gunakan sisa (k-1) fold sebagai training set
   - Train model dan hitung score
3. Rata-rata score dari semua fold
            ''',
            'benefit': 'Lebih reliable daripada single train-test split',
            'interpretation': 'CV Score yang konsisten = model yang robust',
            'example': {
                'cv_scores': [0.85, 0.82, 0.88, 0.84, 0.86],
                'mean': 0.85,
                'std': 0.02,
                'meaning': 'Model konsisten dengan score ~0.85 di berbagai subset data'
            }
        }
    }


def get_preprocessing_details():
    """
    Mengembalikan detail tentang proses preprocessing.
    
    Returns:
        dict: Detail preprocessing dengan penjelasan setiap langkah
    """
    return {
        'overview': 'Preprocessing adalah proses persiapan data sebelum machine learning',
        'importance': [
            'Data quality langsung mempengaruhi model quality',
            'Garbage in, garbage out - data buruk → model buruk',
            '70-80% waktu data scientist dihabiskan untuk preprocessing',
            'Model yang bagus pun akan gagal dengan data yang buruk'
        ],
        'steps': {
            'drop_columns': {
                'name': 'Menghapus kolom yang tidak relevan',
                'example': 'Kolom _id (identifier database)',
                'reason': 'Tidak memiliki predictive value',
                'impact': 'Mengurangi noise dan kompleksitas model'
            },
            'remove_duplicates': {
                'name': 'Menghapus baris duplikat',
                'reason': 'Duplikat memberikan weight berlebih ke data tertentu',
                'impact': 'Data menjadi lebih akurat dan representative'
            },
            'reshape_data': {
                'name': 'Reshape dari wide ke long format',
                'before': 'Setiap tahun adalah kolom',
                'after': 'Setiap tahun-jenis kombinasi adalah baris',
                'reason': 'Format long lebih cocok untuk time series analysis',
                'impact': 'Memudahkan agregasi dan feature engineering'
            },
            'encoding': {
                'name': 'Label Encoding untuk kategori',
                'reason': 'Machine learning models butuh angka, bukan teks',
                'example': 'Banjir=0, Gempa=1, Longsor=2',
                'impact': 'Data siap untuk model'
            },
            'aggregation': {
                'name': 'Agregasi data per tahun',
                'process': 'Sum semua jenis bencana per tahun',
                'result': '15 data points (satu per tahun)',
                'reason': 'Fokus pada trend total bencana per tahun'
            },
            'outlier_handling': {
                'name': 'Handle outlier dengan QuantileTransformer',
                'technique': 'Transform data ke distribusi normal',
                'reason': 'Linear Regression bekerja lebih baik dengan data terdistribusi normal',
                'impact': 'Model lebih robust dan akurat'
            },
            'scaling': {
                'name': 'Feature scaling dengan StandardScaler',
                'formula': 'x_scaled = (x - mean) / std',
                'reason': 'Memastikan semua feature pada skala yang sama',
                'impact': 'Training lebih cepat dan akurat'
            }
        }
    }


def get_prediction_confidence_factors():
    """
    Mengembalikan faktor-faktor yang mempengaruhi confidence level prediksi.
    
    Returns:
        dict: Faktor-faktor dengan penjelasan
    """
    return {
        'factors': {
            'r2_score': {
                'name': 'R² Score',
                'impact': 'Tinggi',
                'description': 'Seberapa baik model fit dengan data',
                'formula': 'R² = 1 - (SS_residual / SS_total)',
                'interpretation': {
                    'high': 'R² > 0.8 → Confidence tinggi',
                    'medium': '0.5 < R² < 0.8 → Confidence sedang',
                    'low': 'R² < 0.5 → Confidence rendah'
                }
            },
            'cv_consistency': {
                'name': 'Cross-Validation Consistency',
                'impact': 'Tinggi',
                'description': 'Konsistensi score di berbagai subset data',
                'interpretation': {
                    'high': 'CV score konsisten (std kecil) → Generalize baik',
                    'low': 'CV score berfluktuasi (std besar) → Overfitting'
                }
            },
            'data_quantity': {
                'name': 'Jumlah Data',
                'impact': 'Sedang',
                'description': 'Semakin banyak data → semakin percaya pada pattern',
                'current': '15 tahun data',
                'recommendation': 'Idealnya >20 tahun untuk lebih robust'
            },
            'data_quality': {
                'name': 'Kualitas Data',
                'impact': 'Sangat Tinggi',
                'description': 'Akurasi dan completeness data historis',
                'factors': [
                    'Jumlah missing values',
                    'Akurasi recording',
                    'Konsistensi metodologi',
                    'Outlier yang valid vs error'
                ]
            },
            'temporal_stability': {
                'name': 'Stabilitas Temporal',
                'impact': 'Tinggi',
                'description': 'Apakah pattern di masa lalu relevan untuk masa depan',
                'concerns': [
                    'Perubahan iklim ekstrem',
                    'Urbanisasi yang cepat',
                    'Perubahan kebijakan mitigasi',
                    'Perioda dengan unusual events'
                ]
            }
        },
        'overall_confidence_calculation': '''
Confidence Level = (R² Score × 0.4) + 
                  (CV Consistency × 0.3) + 
                  (Data Quality × 0.2) + 
                  (Domain Knowledge × 0.1)

Hasilnya adalah nilai 0-1 yang merepresentasikan confidence level
        '''
    }


def get_limitations_and_recommendations():
    """
    Mengembalikan keterbatasan model dan rekomendasi untuk improvement.
    
    Returns:
        dict: Limitations dan recommendations
    """
    return {
        'limitations': {
            'linear_assumption': {
                'issue': 'Model mengasumsikan hubungan linear',
                'reality': 'Bencana alam mungkin memiliki hubungan non-linear',
                'impact': 'Model mungkin miss pola kompleks',
                'solution': 'Gunakan model non-linear (Polynomial Regression, LSTM, dst)'
            },
            'single_feature': {
                'issue': 'Model hanya menggunakan Tahun sebagai feature',
                'missing': 'Tidak ada fitur lain seperti curah hujan, suhu, aktivitas vulkanik',
                'impact': 'Model tidak capture semua faktor yang mempengaruhi bencana',
                'solution': 'Tambahkan multi-feature dari berbagai sumber data'
            },
            'no_causal_analysis': {
                'issue': 'Model tidak menjelaskan MENGAPA bencana terjadi',
                'output': 'Hanya prediksi BERAPA BANYAK bencana',
                'limitation': 'Tidak membantu dalam pemahaman mekanisme bencana',
                'solution': 'Kombinasikan dengan domain knowledge (meteorologi, geologi)'
            },
            'historical_dependency': {
                'issue': 'Prediksi sangat bergantung pada data historis',
                'risk': 'Jika pola berubah drastis, model menjadi tidak akurat',
                'example': 'Perubahan iklim global bisa mengubah frekuensi bencana',
                'mitigation': 'Regular retraining dengan data terbaru'
            },
            'external_factors': {
                'issue': 'Tidak mempertimbangkan faktor eksternal',
                'factors': [
                    'Perubahan iklim global',
                    'Deforestasi',
                    'Urbanisasi',
                    'Perubahan kebijakan lingkungan'
                ],
                'impact': 'Mungkin miss significant shifts dalam frekuensi bencana'
            }
        },
        'recommendations': {
            'short_term': [
                'Regular model retraining dengan data terbaru',
                'Monitor residuals untuk detect systematic errors',
                'Compare predictions dengan domain experts',
                'Document assumptions dan limitations'
            ],
            'medium_term': [
                'Tambahkan weather features (curah hujan, suhu, tekanan)',
                'Tambahkan geological features (aktivitas seismic)',
                'Implementasikan multiple models untuk ensemble',
                'Develop separate models per disaster type'
            ],
            'long_term': [
                'Transisi ke Advanced Models (ARIMA, Prophet, LSTM)',
                'Integrate dengan external data sources',
                'Develop causal inference models',
                'Implement real-time prediction systems',
                'Collaborate dengan domain experts untuk better features'
            ]
        },
        'advanced_models_comparison': {
            'ARIMA': {
                'pros': 'Handle seasonal patterns, auto-regressive',
                'cons': 'Complex, harder to interpret',
                'best_for': 'Time series dengan seasonality'
            },
            'Prophet': {
                'pros': 'Handle trends dan seasonality, robust to outliers',
                'cons': 'Less flexible, slower',
                'best_for': 'Business forecasting, known patterns'
            },
            'LSTM': {
                'pros': 'Handle complex non-linear patterns, long dependencies',
                'cons': 'Need large data, black-box, slow training',
                'best_for': 'Complex sequential data'
            },
            'Ensemble': {
                'pros': 'Better accuracy, robust',
                'cons': 'More complex, harder to maintain',
                'best_for': 'Production systems needing high reliability'
            }
        }
    }


# Export all functions
__all__ = [
    'get_prediction_pipeline_steps',
    'get_algorithm_explanation',
    'get_metrics_explanation',
    'get_preprocessing_details',
    'get_prediction_confidence_factors',
    'get_limitations_and_recommendations'
]
