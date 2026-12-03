import pandas as pd

data = {
    'Name': ['Ali', 'Sara', 'John', 'Mike', 'Emma'],
    'Marks': [85, 78, 92, 67, 88],
    'Department': ['CS', 'IT', 'CS', 'ECE', 'CS']
}

df = pd.DataFrame(data)

print("Original Dataset")
print(df)

print("\nExample 1: Marks > 80")
print(df[df['Marks'] > 80])

print("\nExample 2: Department = CS")
print(df[df['Department'] == 'CS'])

print("\nExample 3: Marks > 80 AND Department = CS")
print(df[(df['Marks'] > 80) & (df['Department'] == 'CS')])

print("\nTotal Records:")
print(len(df[(df['Marks'] > 80) & (df['Department'] == 'CS')]))
