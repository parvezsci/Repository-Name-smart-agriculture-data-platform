from fastapi import FastAPI, UploadFile
import pandas as pd
import joblib
from utils.soil_analysis import analyze_soil

app = FastAPI()

crop_model = joblib.load("models/crop_model.pkl")

yield_model = joblib.load("models/yield_model.pkl")

@app.get("/")
def home():
    return {"message":"Smart Agriculture Platform"}

@app.post("/upload-data")
async def upload(file: UploadFile):

    df = pd.read_csv(file.file)

    df.to_csv("data/farm_data.csv", index=False)

    return {"status":"Data uploaded"}


@app.post("/recommend-crop")

def recommend(data: dict):

    df = pd.DataFrame([data])

    prediction = crop_model.predict(df)

    return {
        "recommended_crop": prediction[0]
    }


@app.post("/predict-yield")

def predict(data: dict):

    df = pd.DataFrame([data])

    pred = yield_model.predict(df)

    return {
        "predicted_yield": float(pred[0])
    }



@app.get("/soil-analysis")

def soil(n:int,p:int,k:int,ph:float):

    result = analyze_soil(n,p,k,ph)

    return result


