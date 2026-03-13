from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
# Load dataset
X, y = load_iris(return_X_y=True)
# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
# Create model
model = DecisionTreeClassifier()
# Train model
model.fit(X_train, y_train)
# Prediction
y_pred = model.predict(X_test)
# Accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))



for titanic data set
   import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("titanic.csv")

# Convert text to numbers
data['Sex'] = data['Sex'].map({'male':0, 'female':1})

# Select features
X = data[['Pclass','Sex','Age','Fare']]
y = data['Survived']

# Remove missing values
data = data.dropna()

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)

# Create model
model = DecisionTreeClassifier()

# Train model
model.fit(X_train,y_train)

# Prediction
y_pred = model.predict(X_test)

print("Accuracy:",accuracy_score(y_test,y_pred)) 

Decision Tree – Play Tennis Dataset
# Import pandas for handling tabular data
import pandas as pd

# Import DecisionTreeClassifier from sklearn
from sklearn.tree import DecisionTreeClassifier


# -----------------------------
# Step 1: Create the dataset
# -----------------------------
# We manually create the dataset given in the slip

data = {
    'Outlook': ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast','Sunny','Sunny','Rain'],
    'Wind': ['Weak','Strong','Weak','Weak','Weak','Strong','Strong','Weak','Weak','Strong'],
    'PlayTennis': ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes']
}

# Convert dictionary into a DataFrame (table format)
df = pd.DataFrame(data)


# -----------------------------
# Step 2: Convert text values to numbers
# -----------------------------
# Machine learning models cannot understand text
# So we convert categories into numeric values

# Outlook encoding
# Sunny = 0
# Overcast = 1
# Rain = 2
df['Outlook'] = df['Outlook'].map({'Sunny':0,'Overcast':1,'Rain':2})

# Wind encoding
# Weak = 0
# Strong = 1
df['Wind'] = df['Wind'].map({'Weak':0,'Strong':1})

# Target variable encoding
# No = 0
# Yes = 1
df['PlayTennis'] = df['PlayTennis'].map({'No':0,'Yes':1})


# -----------------------------
# Step 3: Define Features and Target
# -----------------------------
# X = input features used for prediction
# y = output we want to predict

X = df[['Outlook','Wind']]   # independent variables
y = df['PlayTennis']        # dependent variable


# -----------------------------
# Step 4: Create Decision Tree model
# -----------------------------
# DecisionTreeClassifier creates a classification tree

model = DecisionTreeClassifier()


# -----------------------------
# Step 5: Train the model
# -----------------------------
# fit() trains the model using the dataset

model.fit(X, y)


# -----------------------------
# Step 6: Predict new data
# -----------------------------
# Here we test the model with a new example

# [[1,0]] means:
# Outlook = 1 (Overcast)
# Wind = 0 (Weak)

prediction = model.predict([[1,0]])


# -----------------------------
# Step 7: Print prediction result
# -----------------------------
print("Prediction:", prediction)