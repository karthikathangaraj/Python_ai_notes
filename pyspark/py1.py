from pyspark.sql import SparkSession
from pyspark.sql.functions import sum  

spark = SparkSession.builder \
    .appName("CustomerAnalysis") \
    .master("local[*]") \
    .getOrCreate() 

customers = [
    ("Ravi", 25, "Chennai", 500),
    ("Priya", 35, "Chennai", 1500),
    ("Arun", 40, "Bangalore", 2000),
    ("Divya", 28, "Chennai", 800),
    ("Kiran", 45, "Bangalore", 3000)
] 

columns = [
    "name",
    "age",
    "city",
    "purchase"
]
df = spark.createDataFrame(
    customers,
    columns
)
print("Original Data:")
df.show() 
filtered_df = df.filter(df.age > 30) 
print("Customers above 30:")
filtered_df.show() 
total_purchase = filtered_df.select(
    sum("purchase").alias("total_purchase")
)
print("Total Purchase:")
total_purchase.show() 
spark.stop()