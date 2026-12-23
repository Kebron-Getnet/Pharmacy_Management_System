from database import create_table
from medicine import (
    add_medicine,
    get_medicines,
    search_medicine,
    update_medicine,
    delete_medicine)


create_table()

medicine_id = "TESTMED001"

print(add_medicine(
    medicine_id,
    "Test Medicine",
    "Tablet",
    "TEST-BATCH-001",
    20,
    12.5,
    "2030-12-31",
    "Test Supplier"))

print(search_medicine("Test"))
print(update_medicine(
    medicine_id,
    "Updated Test Medicine",
    "Tablet",
    "TEST-BATCH-001",
    15,
    13.0,
    "2030-12-31",
    "Test Supplier"))

print(get_medicines())
print(delete_medicine(medicine_id))
