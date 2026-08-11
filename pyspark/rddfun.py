from pyspark.sql import SparkSession 

spark = SparkSession.builder \
    .appName("RDDOperations") \
    .master("local[*]") \
    .getOrCreate()

# Get SparkContext
sc = spark.sparkContext 
data = [
    ("Java", 80),
    ("Python", 90),
    ("Java", 70),
    ("Python", 85),
    ("Spark", 95)
]

rdd = sc.parallelize(data)

print("\nOriginal RDD:")
print(rdd.collect())

map_rdd = rdd.map(
    lambda x: (x[0], x[1] + 5)
)

print("\n1. map() - Add 5 marks:")
print(map_rdd.collect()) 


filter_rdd = rdd.filter(
    lambda x: x[1] >= 85
)

print("\n2. filter() - Marks >= 85:")
print(filter_rdd.collect()) 

flatmap_rdd = rdd.flatMap(
    lambda x: [x[0], x[1]]
)

print("\n3. flatMap() - Flatten:")
print(flatmap_rdd.collect())


numbers = sc.parallelize([10, 20, 30, 40])

total = numbers.reduce(
    lambda a, b: a + b
)

print("\n4. reduce() - Total:")
print(total) 



group_rdd = rdd.groupByKey()

group_result = group_rdd.map(
    lambda x: (x[0], list(x[1]))
)

print("\n5. groupByKey():")
print(group_result.collect()) 


reduce_rdd = rdd.reduceByKey(
    lambda a, b: a + b
)

print("\n6. reduceByKey() - Total marks by subject:")
print(reduce_rdd.collect())
sort_data = sc.parallelize([
    (30, "Java"),
    (10, "Python"),
    (50, "Spark"),
    (20, "SQL")
])

sorted_rdd = sort_data.sortByKey()

print("\n7. sortByKey():")
print(sorted_rdd.collect()) 

spark.stop()