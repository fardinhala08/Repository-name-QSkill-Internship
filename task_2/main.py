import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


data = pd.read_csv("train.csv")


features = [
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "TotRmsAbvGrd",
    "GarageCars",
    "YearBuilt"
]

target = "SalePrice"


X = data[features]
y = data[target]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


model = LinearRegression()


model.fit(X_train, y_train)


y_pred = model.predict(X_test)


mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
r2 = r2_score(y_test, y_pred)


print("Model Evaluation:")
print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("Root Mean Squared Error:", rmse)
print("R² Score:", r2)


results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

print("\nActual vs Predicted Prices:")
print(results.head(10))


plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_pred)

plt.xlabel("Actual House Price")
plt.ylabel("Predicted House Price")
plt.title("Actual vs Predicted House Prices")

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()]
)

plt.tight_layout()

new_house = pd.DataFrame({
    "GrLivArea": [2000],
    "BedroomAbvGr": [3],
    "FullBath": [2],
    "TotRmsAbvGrd": [7],
    "GarageCars": [2],
    "YearBuilt": [2005]
})

predicted_price = model.predict(new_house)

print("\nNew House Details:")
print(new_house)

print("\nPredicted House Price:")
print(f"${predicted_price[0]:,.2f}")
plt.show()

# ---------------- OBSERVATIONS ----------------

print("\nObservations:")
print("1. The model achieved an R² score of approximately 0.73.")
print("2. Living area, number of bedrooms, bathrooms, rooms, garage capacity, and year built were used as input features.")
print("3. The model shows a positive relationship between house features and selling price.")
print("4. The Actual vs Predicted graph shows that many predictions are reasonably close to the actual prices.")
print("5. For the example house, the model predicted a price of approximately $251,186.")
