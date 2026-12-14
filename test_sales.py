
from database import create_table
from sales import make_sale, get_sales
from medicine import get_medicines

create_table()

# Sell 10 units of MED001
result = make_sale("MED001", 10)

print(result)

# Display remaining medicine stock
print("\nREMAINING MEDICINES:")

for medicine in get_medicines():
    print(medicine)

# Display sales records
print("\nSALES HISTORY:")

for sale in get_sales():
    print(sale)
