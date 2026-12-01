import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("combined_file.csv")

numeric_features = [

    'bmi',
    'age',
    'systolic_bp'
    
]

scaler = MinMaxScaler()

df[numeric_features] = scaler.fit_transform(df[numeric_features])

df.to_csv("diabetes_risk.csv", index=False)

print(" Min-Max Scaling complete. Output saved to 'heart_attack_scaled_minmax.csv'")