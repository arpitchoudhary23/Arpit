import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

data = {
    'StudyHours': [1, 2, 3, 4, 5, 6, 7, 8],
    'TestScore': [50, 55, 65, 70, 75, 80, 85, 90]
}

df = pd.DataFrame(data)

X = df[['StudyHours']]
y = df['TestScore']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = DecisionTreeRegressor()


model.fit(X_train, y_train)

# predictions = model.predict(X_test)

print(predictions)
input_no = float(input("enter hours of study"))
predicted_score = pd.DataFrame([[input_no]],columns=['StudyHours'])
prediction = model.predict(predicted_score)

print("Predictions:")
print(prediction)