# QUALITY & DEFECT REDUCTION - PYTHON (Q5 & Q6)

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans

# Load dataset (update path if needed)
df = pd.read_csv('quality_data.csv')

# Create DefectRate if not present
if 'DefectRate' not in df.columns:
    df['DefectRate'] = df['DefectCount'] / df['ProductionUnits']

# =========================
# Q5: Regression
# =========================

X = df[['Temperature','Vibration','Pressure','EnergyConsumption','ProductionUnits']]
y = df['DefectRate']

model = LinearRegression()
model.fit(X, y)

print("=== Q5: Regression Feature Importance ===")
for col, coef in zip(X.columns, model.coef_):
    print(f"{col}: {coef}")

# =========================
# Q6: Clustering
# =========================

features = df[['DefectRate','Vibration','Temperature','Pressure']]

kmeans = KMeans(n_clusters=3, random_state=42)
df['Cluster'] = kmeans.fit_predict(features)

print("\\n=== Q6: Cluster Summary ===")
print(df.groupby('Cluster').mean())

# Save output
df.to_csv('output_with_clusters.csv', index=False)

print("\\nDone! Output saved as 'output_with_clusters.csv'")