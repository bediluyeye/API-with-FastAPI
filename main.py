from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="Bank Churn API")

df = pd.read_csv("Bank_Churn_Classification_Dataset.csv")

@app.get("/")
def home():
    return {
        "message": "API Bank Churn active",
        "total_records": len(df)
    }

@app.get("/data")
def get_all_data():
    return df.to_dict(orient="records")

@app.get("/columns")
def get_columns():
    return {
        "columns": df.columns.tolist()
    }

@app.get("/stats")
def get_stats():
    return {
        "shape": df.shape,
        "missing_values": df.isnull().sum().to_dict(),
        "numeric_summary": df.describe().to_dict()
    }

@app.get("/record/{index}")
def get_record(index: int):
    if index < 0 or index >= len(df):
        return {"error": "Index invalide"}
    
    return df.iloc[index].to_dict()

@app.get("/filter/churn/{value}")
def filter_churn(value: int):
    filtered = df[df["Churn"] == value]
    return {
        "count": len(filtered),
        "data": filtered.to_dict(orient="records")
    }

