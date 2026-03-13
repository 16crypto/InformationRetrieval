import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as 
df = pd.read_csv("car.csv")
print("CSV file data")
print(df)
# 1. CHECK MISSING VALUES
print("\nChecking missing values")
print(df.isnull())
print("\nColumn wise missing values")
print(df.isnull().sum())
print("\nTotal missing values")
print(df.isnull().sum().sum())
# 2. HANDLE MISSING VALUES
df_fill = df.fillna(0)
print("\nAfter fillna")
print(df_fill)
df_drop = df.dropna()
print("\nAfter dropna")
print(df_drop)
df_replace = df.replace(to_replace=np.nan, value="abc")
print("\nAfter replace")
print(df_replace)

# 3. OUTLIER DETECTION
sns.boxplot(df["Buy Price"])
plt.title("Outlier Detection using Boxplot")
plt.show()
# 4. DATA MANIPULATION
# sorting data
sorted_data = df.sort_values(by=['Make'])
print("\nSorted Data:")
print(sorted_data)
# filtering rows
filtered_rows = df.query('`Buy Price` > 5000')
print("\nFiltered Rows:")
print(filtered_rows)
# filtering columns
filtered_columns = df.filter(['Make','Buy Price'])
print("\nFiltered Columns:")
print(filtered_columns)
# grouping data
group_data = df.groupby('Make')
print("\nGrouped Data:")
print(group_data.first())




#template for transformation car.csv is differneti very example
import pandas as pd
# read the csv file into dataframe
df = pd.read_csv("car.csv")
# display the original dataset
print("Original Dataset:")
print(df)
# 1. Display records where Sell Price > 4000
# filter rows where Sell Price is greater than 4000
filtered_data = df[df['Sell Price'] > 4000]
print("\nCars with Sell Price greater than 4000:")
print(filtered_data)
# 2. Sort car data in ascending order
# sort the dataset by Sell Price in ascending order
sorted_data = df.sort_values(by='Sell Price')
print("\nSorted Data (Ascending Order by Sell Price):")
print(sorted_data)
# 3. Group data according to Make
# group the dataset based on car Make
group_data = df.groupby('Make').first()
print("\nGrouped Data according to Make:")
print(group_data)


# program template of country csv country csv is same
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# read csv file
df = pd.read_csv("data.csv")
print("Original Dataset")
print(df)
# Check missing values
print("\nMissing Values")
print(df.isnull())
print("\nColumn wise missing values")
print(df.isnull().sum())
# Handle missing values
# replace missing Age with mean
df['Age'].fillna(df['Age'].mean(), inplace=True)
print("\nDataset after handling missing values")
print(df)
# Detect Outliers
sns.boxplot(df['Salary'])
plt.title("Outlier Detection (Salary)")
plt.show()