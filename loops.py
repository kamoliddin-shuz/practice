""" LOOP operators
(1) for
(2) break/else
(3) while
"""

print("==== for operator ====")
# Iterable objects > string dict tuple list range map filter
text = "MIT"
numbs = [10, 7, 3, 4]
car_obj = dict(brand="Ferrari", year=2025)
range_obj = range(2) # [0, 2)

for letter in text:
    print(f"the letter: {letter}")

print("----")
for number in numbs:
    print(f"the number: {number}")

print("----")
for hjk in range_obj:
    print(f"the element: {hjk}")

print("----")
for key in car_obj:
    print(f"the key: {key} => value: {car_obj.get(key)}")

'''    print("----")
for x in range(1, 30, 5):
    print(f"the x: {x}")'''

print("==== break/else ====")
for x in range(1, 20, 5):
    print(f"the x: {x}")
    if x > 17:
        print("Reached break")
        break
else:
    print("Executed successfully")


    print("==== while operator ====")
numb = 100
while numb < 79:
    numb -= 20
    print(f"the numb equals {numb}")

print("----")
count = 0
while True:
    count += 1
    x = int(input("Find number "))

    if x == 1:
        print(f"You found number in {count} steps")
        break
    else:
        print("Wrong, please find again!")
