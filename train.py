import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib

# load dataset
url = "https://raw.githubusercontent.com/plotly/datasets/refs/heads/master/earthquakes-23k.csv"
df = pd.read_csv(url)

print("Columns: ", df.columns.tolist())

# Select relevant features and target variable
features = ["Latitude", "Longitude"]
target = "Magnitude"

X = df[features]
y = df[target]

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"Training samples: {len(X_train)}, Testing samples: {len(X_test)}")

# Initialize and train the model
model = GradientBoostingRegressor()
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Mean Squared Error: {mse}")
print(f"R^2 Score: {r2}")

# Save the trained model to a file
joblib.dump(model, "earthquake_model.pkl")
print("Model trained and saved as 'earthquake_model.pkl'")
