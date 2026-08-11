from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris

iris = load_iris()

# Features
X = iris.data

# Target
y = iris.target
# First split into Train and Temp
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Split Temp into Validation and Test
X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.5,
    random_state=42
)

print(len(X_train))
print(len(X_val))
print(len(X_test))