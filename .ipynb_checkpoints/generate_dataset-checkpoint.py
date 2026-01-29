import pandas as pd
import random
from datetime import datetime, timedelta

# ----------------------------
# Configuración
# ----------------------------
num_rows = 300

products = ["Laptop", "Phone", "Headphones", "Keyboard", "Mouse", None]
categories = ["Electronics", "Accessories", None]
payment_methods = ["Credit Card", "Debit Card", "Cash", "Online", None]
cities = ["Toronto", "Vancouver", "Montreal", "Calgary", None]

start_date = datetime(2024, 1, 1)

data = []

# ----------------------------
# Generación de datos
# ----------------------------
for i in range(1, num_rows + 1):
    row = {
        "order_id": i,
        "date": start_date + timedelta(days=random.randint(0, 365)),
        "product": random.choice(products),
        "category": random.choice(categories),
        "quantity": random.choice([1, 2, 3, 4, 5, None]),
        "price": random.choice([19.99, 49.99, 99.99, 499.99, 999.99, None]),
        "payment_method": random.choice(payment_methods),
        "city": random.choice(cities)
    }
    data.append(row)

df = pd.DataFrame(data)

# ----------------------------
# Guardar CSV
# ----------------------------
df.to_csv("data/sales_data_raw.csv", index=False)

print("Dataset generado: data/sales_data_raw.csv")