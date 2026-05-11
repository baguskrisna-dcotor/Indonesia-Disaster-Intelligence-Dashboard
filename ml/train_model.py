# =====================================================
# MACHINE LEARNING BENCANA ALAM INDONESIA (UPGRADED)
# =====================================================

# =========================
# 1. IMPORT LIBRARY
# =========================

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler, QuantileTransformer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib

# =========================
# 2. LOAD DATA
# =========================

data = pd.read_csv("data/Dataset Benacana Alam Indonesia 2010 - 2024.csv")
print("DATA AWAL:")
print(data.head())

# =========================
# 3. EDA
# =========================

print("\nINFO DATA:")
print(data.info())
print("\nDESKRIPSI:")
print(data.describe())
print("\nMISSING VALUE:")
print(data.isnull().sum())

# =========================
# 4. DATA CLEANING
# =========================

data = data.drop(columns=["_id"])
data = data.drop_duplicates()

# =========================
# 5. RESHAPING DATA
# =========================

data_melt = data.melt(
    id_vars=["JENIS BENCANA"],
    var_name="Tahun",
    value_name="Jumlah"
)
data_melt["Tahun"] = data_melt["Tahun"].astype(float).astype(int)

# =========================
# 6. ENCODING
# =========================

le = LabelEncoder()
data_melt["Jenis_Encoded"] = le.fit_transform(data_melt["JENIS BENCANA"])

# =========================
# 7. ANALISIS DATA
# =========================

total_per_tahun = data_melt.groupby("Tahun")["Jumlah"].sum().reset_index()

# =========================
# 8. VISUALISASI
# =========================

plt.figure(figsize=(10,5))
plt.plot(total_per_tahun["Tahun"], total_per_tahun["Jumlah"], marker="o")
plt.title("Total Bencana per Tahun")
plt.grid()
plt.savefig("static/img/total_bencana_per_tahun.png")  # Save instead of show
plt.close()

# =========================
# 9. HANDLE OUTLIER (QuantileTransformer)
# =========================

qt = QuantileTransformer(output_distribution='normal', random_state=42)
total_per_tahun["Jumlah_norm"] = qt.fit_transform(total_per_tahun[["Jumlah"]])

# =========================
# 10. FEATURE & TARGET
# =========================

X = total_per_tahun[["Tahun"]]
y = total_per_tahun["Jumlah_norm"]

# =========================
# 11. SPLIT DATA
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =========================
# 12. SCALING
# =========================

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# =========================
# 13. MODEL (REGRESSION)
# =========================

model = LinearRegression()
model.fit(X_train_scaled, y_train)

# =========================
# 14. EVALUASI
# =========================

y_pred = model.predict(X_test_scaled)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("\nMSE:", mse)
print("R2:", r2)

# Cross Validation
cv_scores = cross_val_score(model, X, y, cv=5)
print("\nCV SCORE:", cv_scores)
print("RATA-RATA:", cv_scores.mean())

# =========================
# 15. VISUALISASI HASIL
# =========================

plt.figure(figsize=(8,5))
plt.scatter(X_test, y_test, label="Actual")
plt.scatter(X_test, y_pred, label="Predicted")
plt.legend()
plt.title("Actual vs Predicted")
plt.savefig("static/img/actual_vs_predicted.png")
plt.close()

# =========================
# 16. PREDIKSI 2025
# =========================

tahun_2025_scaled = scaler.transform([[2025]])
pred_2025_norm = model.predict(tahun_2025_scaled)
# balikkan ke skala asli
pred_2025 = qt.inverse_transform(pred_2025_norm.reshape(-1,1))
pred_2025_int = int(pred_2025[0][0])
print("\nPREDIKSI TOTAL BENCANA 2025:", pred_2025_int)

# =========================
# 17. PREDIKSI PER JENIS BENCANA
# =========================

hasil = []
for bencana in data_melt["JENIS BENCANA"].unique():
    subset = data_melt[data_melt["JENIS BENCANA"] == bencana]
    
    X_b = subset[["Tahun"]]
    y_b = subset["Jumlah"]
    
    model_b = LinearRegression()
    model_b.fit(X_b, y_b)
    
    pred = model_b.predict([[2025]])[0]
    hasil.append((bencana, pred))

pred_df = pd.DataFrame(hasil, columns=["Jenis Bencana", "Prediksi"])
pred_df = pred_df.sort_values(by="Prediksi", ascending=False)

print("\nBENCANA DOMINAN 2025:")
print(pred_df.head(1))

# =========================
# 18. SIMPAN MODEL
# =========================

joblib.dump(model, "ml/model_bencana.pkl")
joblib.dump(scaler, "ml/scaler.pkl")
joblib.dump(qt, "ml/transformer.pkl")
joblib.dump(le, "ml/label_encoder.pkl")

# Save metrics and predictions
metrics = {
    'mse': mse,
    'r2': r2,
    'pred_2025': pred_2025_int,
    'bencana_dominan': pred_df.iloc[0]['Jenis Bencana'],
    'pred_dominan': float(pred_df.iloc[0]['Prediksi'])
}
joblib.dump(metrics, "ml/metrics.pkl")
joblib.dump(pred_df, "ml/predictions_2025.pkl")

print("\nMODEL, SCALER, METRICS & PREDICTIONS BERHASIL DISIMPAN")

# =========================
# 19. BOXPLOT
# =========================

plt.figure(figsize=(12,6))
sns.boxplot(x="Tahun", y="Jumlah", data=data_melt)
plt.xticks(rotation=45)
plt.title("Distribusi Bencana per Tahun")
plt.savefig("static/img/boxplot_distribusi.png")
plt.close()