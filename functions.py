''' FUNCTIONS
(1) DEFINE vs CALL
(2) Parametr vs Argument
(3) Keyword & default arguments
(4) Scope
'''

print("===== DEFINE (Parametr) vs CALL (Argument) =====")
# build in function > print() type()
# Function - reusable block of code!
# Instead of block {} in JAVA, Python uses indentation!


# DEFINE - build / Parametr
def greet(a):
    print(f"How are you, {a}")

def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL - execute / Argument
# greet('Jackson')
result1 = greet('Jackson')
print("result1:", result1)

result2 = greeting("Justin")
print("result2:", result2)


print("===== Keyword & default arguments =====")


# DEFINE
def give_great(name, age=21):
    print("give_great is executed")
    return f"Hi {name}, you are {age} years old!"


# CALL
result3 = give_great(name="Jackson", age=21)
print("result3:", result3)

result4 = give_great(name="Jack")
print("result4:", result4)


print("===== Scope =====")
b = 100 #3


# DEFINE 
def calculate(a, b): #2
    c = a * b #1
    print(f"c value: {c}")


# CALL
calculate(5, 10)