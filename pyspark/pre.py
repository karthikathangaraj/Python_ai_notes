from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CacheDemo") \
    .master("local[*]") \
    .getOrCreate()
sc = spark.sparkContext 
rdd = sc.parallelize([1, 2, 3, 4, 5])

result = rdd.map(lambda x: x * 10) 

result.cache() 
print(result.collect()) 

print(result.count()) 

spark.stop()