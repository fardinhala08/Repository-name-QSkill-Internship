# Task 2 - House Price Prediction Using Linear Regression

## Objective

Develop a machine learning model to predict house prices using features such as living area, bedrooms, bathrooms, rooms, garage capacity, and year built.

## Dataset

The dataset was obtained from Kaggle's House Prices dataset.

The dataset contains 1460 house records and 81 columns.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

## Features Used

- GrLivArea - Above-ground living area
- BedroomAbvGr - Number of bedrooms
- FullBath - Number of full bathrooms
- TotRmsAbvGrd - Total rooms above ground
- GarageCars - Garage capacity
- YearBuilt - Year the house was built

## Machine Learning Model

Linear Regression was used to learn the relationship between the selected house features and `SalePrice`.

The dataset was divided into:

- 80% training data
- 20% testing data

## Model Results

- R² Score: 0.7282
- Mean Absolute Error: 30538.90
- Root Mean Squared Error: 45657.58

## Example Prediction

For a house with:

- Living area: 2000 sq ft
- Bedrooms: 3
- Bathrooms: 2
- Total rooms: 7
- Garage capacity: 2 cars
- Year built: 2005

The predicted house price was:

**$251,186.06**

## Visualization

The project includes an Actual vs Predicted House Prices scatter plot to compare the model's predictions with actual prices.

## How to Run

Install the required libraries:

```bash
pip install pandas numpy scikit-learn matplotlib