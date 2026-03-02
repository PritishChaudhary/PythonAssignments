def generate_invoice(customer_name: str="Guest", *items: str, **charges: float) -> str:

    lines = [f"Invoice for {customer_name}:"]

    #Items Section
    if items:
        lines.append("Items:")
        # Each item on its own line with format: - <item_name>
        for item in items:
            lines.append(f"- {item}")

    #Charges Section
    if charges:
        lines.append("Charges:")
        # Each charge on its own line with format: <Charge_name>: <amount>
        for charge, amount in charges.items():
            lines.append(f"{charge.capitalize()}: {amount}")

    #Total Amount Due at the end
    total = sum(charges.values())
    lines.append(f"Total Amount Due: {total}")

    return "\n".join(lines)

#Test
print(generate_invoice("Amit", "Burger", "Fries", tax=50.0, service=20.0))
print()
print(generate_invoice("Riya", tax=30.0))
print()
print(generate_invoice())
print()
print(generate_invoice("John", "Pizza", "Coke"))