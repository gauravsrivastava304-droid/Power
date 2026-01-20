import csv

# Sample data
data = [
    ["Name", "Age", "City"],
    ["Alice", 23, "New York"],
    ["Bob", 30, "London"],
    ["Charlie", 25, "Paris"]
]

# Create CSV file
with open("people.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("CSV file created successfully!")
