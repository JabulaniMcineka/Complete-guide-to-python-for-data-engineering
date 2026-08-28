import csv

# Writing to a CSV file
with open('C:/Users/Jabulani.Mcineka/workspace/Complete-guide-to-python-for-data-engineering/Data/Order.csv', mode='r') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        print(row)

data = [
    ["Name", "Age", "City"],
    ["Alice", 30, "New York"],
    ["Bob", 25, "Los Angeles"],
    ["Charlie", 35, "Chicago"]
]
# Writing to a CSV file     

with open('C:/Users/Jabulani.Mcineka/workspace/Complete-guide-to-python-for-data-engineering/Data/Output.csv', mode='w', newline='') as file:
    csv_writer = csv.writer(file)
    csv_writer.writerows(data)