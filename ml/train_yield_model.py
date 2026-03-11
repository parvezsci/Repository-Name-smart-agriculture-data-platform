import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# sample dataset
data = {
    "rainfall":[100,120,80,90,110],
    "temperature":[25,28,22,24,26],
    "humidity":[60,65,55,58,63],
    "yield":[30,35,25,28,32]
}

df = pd.DataFrame(data)

X = df[["rainfall","temperature","humidity"]]
y = df["yield"]

model = LinearRegression()

model.fit(X,y)

joblib.dump(model,"models/yield_model.pkl")

print("Yield model created")