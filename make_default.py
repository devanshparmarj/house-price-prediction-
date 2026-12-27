import os
import pandas as pd

X = pd.read_csv("train.csv").drop(columns=["Id", "SalePrice"])
defaults = X.mode().iloc[0]
numeric = X.select_dtypes("number").columns
defaults[numeric] = X[numeric].median()

os.makedirs("frontend", exist_ok=True)
defaults.to_json("frontend/defaults.json", indent=2)
print("Saved", len(defaults), "features")