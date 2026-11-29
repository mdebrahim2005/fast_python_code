student_info ={
    "ibrahim": {
        "name": "md Ibrahim",
        "age": 20,
        "major": "Computer Science",
        "number": 1234567890
    },
    "tamim": {
        "name": "md Tamim",
        "age": 21,
        "major": "Mathematics",
        "number": 9876543210
    },
    "year": 2024
}

print(student_info["ibrahim"]["name"])

# access items 

x=student_info.keys()
print(x);

# change values
student_info["ibrahim"]["age"] = 21
print(student_info["ibrahim"]["age"])

# add items
student_info["ibrahim"]["email"] = "ibrahim@example.com"
print(student_info["ibrahim"])

# remove items 
student_info["ibrahim"].pop("email")
print(student_info["ibrahim"])


# loop through dictionary
for y in student_info:
    print(y)
for j in student_info["ibrahim"].values():
    print(j)

for k in student_info.items():
    print(k)