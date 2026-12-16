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

