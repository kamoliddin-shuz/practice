print("===== Iterable objects & RANGE =====")
# Iterable objects > string dict tuple list range map filter

range_obj = range(10)
print("range_obj:", range_obj)

for letter in "MIT":
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"the element: {ele}")


print("===== DICTIONARY =====")
# Dictionary is JSON object!
person = {"name": "Jackson", "age": 21, "single": False}
person_obj = dict(name="Justin", age=22, single=False)
print(f"person: {person}")
print(f"person_obj: {person_obj}")

#name = person["name"]
#print(f"name: {name}")

# method: get()
# name = person_obj["name"]
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f"name: {name}, hobby: {hobby}, balance: {balance}")

del person_obj["single"]
for key in person_obj:
    print(f"A key: {key} > value {person_obj.get(key)}")
    


