from sklearn.metrics import mean_squared_error
import math

actual = [50, 65, 80, 40, 55]
predicted = [52, 60, 85, 42, 58] 
mse = mean_squared_error(actual, predicted) 
rmse = math.sqrt(mse)
print(mse)
print(rmse)