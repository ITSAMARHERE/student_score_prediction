import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load dataset
data = pd.read_csv("data.csv")

print("\nDataset:")
print(data)

# -----------------------
# Data Cleaning
# -----------------------
print("\nMissing Values:")
print(data.isnull().sum())

# -----------------------
# Exploratory Data Analysis
# -----------------------
sns.pairplot(data)
plt.show()

# Correlation
print("\nCorrelation:")
print(data.corr())

# -----------------------
# Feature Engineering
# -----------------------
X = data[['StudyHours', 'Attendance']]
y = data['Score']

# -----------------------
# Train Test Split
# -----------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# -----------------------
# Model Training
# -----------------------
model = LinearRegression()
model.fit(X_train, y_train)

# -----------------------
# Prediction
# -----------------------
predictions = model.predict(X_test)

# Accuracy
accuracy = r2_score(y_test, predictions)
print("\nModel Accuracy:", accuracy * 100)

# -----------------------
# Visualization
# -----------------------
plt.scatter(y_test, predictions)
plt.xlabel("Actual Scores")
plt.ylabel("Predicted Scores")
plt.title("Actual vs Predicted")
plt.show()

# -----------------------
# Result Interpretation
# -----------------------
print("\nCoefficients:")
print("Study Hours Impact:", model.coef_[0])
print("Attendance Impact:", model.coef_[1])
