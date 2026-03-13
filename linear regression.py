import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

height=np.array([151,174,138,186,128,136,179,163,152]).reshape(-1,1)
weight=np.array([63,81,56,91,47,57,76,72,62])

model= LinearRegression()
model.fit(height,weight)
predicted_weight=model.predict(height)
print(predicted_weight)

plt.scatter(height,weight,color="blue")
plt.plot(height,predicted_weight,color="red")
plt.xlabel("height")
plt.ylabel("weight")
plt.title("linearregression")
plt.show()