from pyspark.sql import SparkSession 
from pyspark.sql.types import * 

spark = SparkSession.builder \
    .appName("DataTypesExample") \
    .master("local[*]") \
    .getOrCreate()
# Data
data = [
    (
        1,
        "Arun",
        25,
        9876543210,
        5.8,
        50000.75,
        True,
        ["Python", "PySpark", "SQL"],
        {"Python": 90, "SQL": 85},
        ("Chennai", "Tamil Nadu", 600043)
    ),
    (
        2,
        "Priya",
        28,
        9876543211,
        5.6,
        65000.50,
        False,
        ["Java", "Spring", "SQL"],
        {"Java": 95, "SQL": 90},
        ("Bangalore", "Karnataka", 560001)
    )
]
schema = StructType([
    StructField("id", IntegerType(), False),
    StructField("name", StringType(), True),
    StructField("age", IntegerType(), True),
    StructField("phone", LongType(), True),
    StructField("height", FloatType(), True),
    StructField("salary", DoubleType(), True),
    StructField("is_active", BooleanType(), True),

StructField(
    "skills",
    ArrayType(StringType()),
    True
),
StructField(
    "marks",
    MapType(StringType(), IntegerType()),
    True
),
StructField(
    "address",
    StructType([
        StructField("city", StringType(), True),
        StructField("state", StringType(), True),
        StructField("pincode", IntegerType(), True)
    ]),
    True
)
])
df = spark.createDataFrame(data, schema)   
df.show()
df.printSchema()
spark.stop()