customers = [
    {"name": "Ravi", "age": 25, "city": "Chennai", "purchase": 500},
    {"name": "Priya", "age": 35, "city": "Chennai", "purchase": 1500},
    {"name": "Arun", "age": 40, "city": "Bangalore", "purchase": 2000},
    {"name": "Divya", "age": 28, "city": "Chennai", "purchase": 800},
    {"name": "Kiran", "age": 45, "city": "Bangalore", "purchase": 3000}
]
filtered_customers = [
    customer
    for customer in customers
    if customer["age"] > 30
]
total_purchase = sum(
    customer["purchase"]
    for customer in filtered_customers
)
print("Customers above 30:")

for customer in filtered_customers:
    print(customer)
print("Total Purchase:", total_purchase)