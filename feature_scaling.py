from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler

X,y=load_iris(return_X_y=True)

scalar=StandardScaler()
x_standard=scalar.fit_transform(X)

norm=MinMaxScaler()
X_normal=norm.fit_transform(X)

print("standardized")
print(x_standard[:5])

print("normalized")
print(X_normal[:5])