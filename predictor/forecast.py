
import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("metrics_sample.csv")

X = data[['time']]
y = data['requests']

model = LinearRegression()
model.fit(X,y)

prediction = model.predict([[7]])

print("Predicted requests/sec:", int(prediction[0]))
