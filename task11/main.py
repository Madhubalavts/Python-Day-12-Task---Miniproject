import json

data = {"name": "Sathesh", "age": 25, "city": "New York"}

# Convert and save to file
with open("data.json", "w") as f:
    json.dump(data, f)

# Read back
with open("data.json", "r") as f:
    result = json.load(f)

print("JSON data read from file:", result)
