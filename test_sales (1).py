
from database import create_table
from sales import make_sale, get_sales
from medicine import get_medicines

create_table()

# process a sale of 10 units of medicine MED001
result = make_sale("MED001", 10)

print(result)

# retrieve and display the remaining medicine stock after the sale
print("\nREMAINING MEDICINES:")

for medicine in get_medicines():
    print(medicine)
#dispaly the sales history
print("\nSALES HISTORY:")

for sale in get_sales():
    print(sale)
