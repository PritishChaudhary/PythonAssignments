# Task 1: Create customer dictionary
customer = {
    "name": "John Doe",
    "age": 32,
    "city": "New York"
}
print("Task 1:", customer)

# Task 2: Add email and phone
customer["email"] = "johndoe@email.com"
customer["phone"] = "+1-9876543210"
print("\nTask 2:", customer)

# Task 3: Print name and city values
print("\nTask 3:")
print("Name:", customer["name"])
print("City:", customer["city"])

# Task 4: Check whether "email" key exists
print("\nTask 4:")
print("'email' exists in customer:", "email" in customer)

# Task 5: Delete "age" field
del customer["age"]
print("\nTask 5:", customer)

# Task 6: Print all keys, values and items
print("\nTask 6:")
print("Keys:", list(customer.keys()))
print("Values:", list(customer.values()))
print("Items:", list(customer.items()))

# Task 7: Remove and print last inserted key-value pair
last_item = customer.popitem()
print("\nTask 7 - Removed last item:", last_item)
print("Dictionary after popitem:", customer)

# Task 8: Use .get() to access non-existing key "membership"
print("\nTask 8:")
print("Membership:", customer.get("membership"))

# Task 9: Update dictionary with address
customer.update({"address": "221B Baker Street"})
print("\nTask 9 - Final Dictionary:", customer)