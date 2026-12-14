print("====== number ======")
# in JAVA, variable is a name storage location!
# in Python, variable is named reference!

count = 100
count_type = type(count)
print(f"The count: {count} and type: {count_type}")

result1 = count.bit_count() # method
result2 = count.numerator # state
print(result1, result2)

print("===== string =====")
# METHODS: upper() lower() title() find() replace()

course = "AI Python Fullstack"
result = type(course)
print(f"The result (1): {result}")

result = course.title()
print(f"The result (2): {result}")

result = course.upper()
print(f"The result (3): {result}")

result = course.replace("Fullstack", "MasterClass")
print(f"The result (4): {result}")
print(course)