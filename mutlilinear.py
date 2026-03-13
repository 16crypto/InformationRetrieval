# pima dataset for diabetes
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Step 1: Load dataset
data = pd.read_csv("diabetes.csv")

# Step 2: Separate features and target
X = data.drop("Outcome", axis=1)   # independent variables
y = data["Outcome"]                # dependent variable

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 4: Create model
model = LinearRegression()

# Step 5: Train model
model.fit(X_train, y_train)

# Step 6: Predict values
y_pred = model.predict(X_test)

# Step 7: Evaluate model
print("Predicted values:", y_pred[:5])
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))