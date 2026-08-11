
from pyspark.sql import SparkSession 

spark = SparkSession.builder \
    .appName("MapExample") \
    .master("local[*]") \
    .getOrCreate() 

sc = spark.sparkContext

data = [
    "Hello World",
    "PySpark is Easy",
    "Spark is Fast"
]

rdd = sc.parallelize(data)
words = rdd.map(lambda line: line.split())

print(words.collect()) 

print("Original RDD:")
print(rdd.collect())

print("After map():")
print(words.collect())

# 6. Stop Spark
spark.stop()