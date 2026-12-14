
from database import create_table
from medicine import add_medicine, get_medicines, search_medicine

# Create database table
create_table()

# Add a test medicine
result = add_medicine(
    "MED001",
    "Paracetamol",
    "Tablet",
    "BTH001",
    500,
    2.50,
    "2028-06-30",
    "ABC Supplier"
)

print(result)

# Display all medicines
print("\nALL MEDICINES:")

medicines = get_medicines()

for medicine in medicines:
    print(medicine)

# Search for a medicine
print("\nSEARCH RESULT:")

results = search_medicine("Paracetamol")

for medicine in results:
    print(medicine)
