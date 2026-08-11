# A telecom company wants to predict the Monthly Bill.

# Features:

# Data Usage
# Call Hours
# SMS
# Roaming Charges
# OTT Subscription
# International Calls

# The model may try to fit every small variation in the data. 


import pandas as pd
from sklearn.linear_model import Ridge
data = {
    "DataUsage":[5,10,15,20,25,30],
    "CallHours":[20,40,60,80,100,120],
    "SMS":[100,200,250,300,350,400],
    "MonthlyBill":[250,450,650,850,1050,1250]
}

df = pd.DataFrame(data) 
X = df[["DataUsage","CallHours","SMS"]]

y = df["MonthlyBill"]
model = Ridge(alpha=1.0)
model.fit(X,y)
new_customer = [[18,70,280]]

prediction = model.predict(new_customer)

print(prediction)