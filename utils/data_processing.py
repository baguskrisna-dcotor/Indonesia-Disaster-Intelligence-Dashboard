import pandas as pd
import numpy as np

def load_data():
    """Load the disaster data from CSV."""
    data = pd.read_csv("data/Dataset Benacana Alam Indonesia 2010 - 2024.csv")
    return data

def clean_data(data):
    """Clean the data: drop _id, duplicates."""
    data = data.drop(columns=["_id"], errors='ignore')
    data = data.drop_duplicates()
    return data

def reshape_data(data):
    """Reshape data to long format."""
    data_melt = data.melt(
        id_vars=["JENIS BENCANA"],
        var_name="Tahun",
        value_name="Jumlah"
    )
    data_melt["Tahun"] = data_melt["Tahun"].astype(float).astype(int)
    return data_melt

def get_total_per_year(data_melt):
    """Get total disasters per year."""
    return data_melt.groupby("Tahun")["Jumlah"].sum().reset_index()

def get_total_per_type(data_melt):
    """Get total disasters per type."""
    return data_melt.groupby("JENIS BENCANA")["Jumlah"].sum().reset_index()

def get_stats(data_melt):
    """Get basic statistics."""
    total_bencana = data_melt["Jumlah"].sum()
    total_jenis = data_melt["JENIS BENCANA"].nunique()
    tahun_min = data_melt["Tahun"].min()
    tahun_max = data_melt["Tahun"].max()
    return {
        "total_bencana": int(total_bencana),
        "total_jenis": total_jenis,
        "tahun_data": f"{tahun_min}-{tahun_max}"
    }