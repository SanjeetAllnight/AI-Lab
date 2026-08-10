intValue = 10
complexValue = 3 + 5j
floatValue = 12.5
boolValue = True
variables = [
    ("Integer", intValue),
    ("Complex", complexValue),
    ("Float", floatValue),
    ("Boolean", boolValue),
]
print("Variable Type Details")
for name, value in variables:
    print(f"{name} value: {value}")
    print(f"Data type: {type(value)}")
    print(f"Class: {value.__class__}")
    print()
