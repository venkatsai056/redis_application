import redis
import json
import time

print("Connecting to Redis...")

# Try connection 5 times
for i in range(5):
    try:
        r = redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True
        )
        r.ping()
        print("Successfully connected!")
        break
    except Exception as e:
        print(f"Retrying... {i+1}/5: {e}")
        time.sleep(2)
else:
    print("Failed to connect to Redis after 5 attempts.")
    exit()

# Ask user to enter details
print("\nEnter New Customer Details")
customer_id = input("Customer ID: ")
name = input("Name: ")
age = input("Age: ")
city = input("City: ")

customer_data = {
    "name": name,
    "age": age,
    "city": city
}

# Store in Redis
r.set(f"customer:{customer_id}", json.dumps(customer_data))

print("\nCustomer added successfully!")
print("Stored data:", r.get(f"customer:{customer_id}"))
