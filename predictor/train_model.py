import argparse
import pathlib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import joblib
import os

def main():
    # Parse CLI arguments
    parser = argparse.ArgumentParser(description="Train linear regression model for sales prediction")
    parser.add_argument("--data", type=str, default="data/advertising_sales_data.csv", help="Path to CSV with Advertising_Spend and Sales_Revenue columns")
    args = parser.parse_args()

    data_path = pathlib.Path(args.data)
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found: {data_path.absolute()}")

    # Load dataset
    df = pd.read_csv(data_path)
    # Rename columns if needed
    if list(df.columns) != ["Advertising_Spend", "Sales_Revenue"]:
        df.columns = ["Advertising_Spend", "Sales_Revenue"]

    # Define features and target
    X = df[['Advertising_Spend']]
    y = df['Sales_Revenue']

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Evaluate model
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    print(f"Model Trained | R² Score: {r2:.4f}")

    # Save model
    output_path = pathlib.Path(__file__).resolve().parent / "linear_regression_model.pkl"
    joblib.dump(model, output_path)
    print(f" Model saved to: {output_path.relative_to(pathlib.Path.cwd())}")

if __name__ == "__main__":
    main()
