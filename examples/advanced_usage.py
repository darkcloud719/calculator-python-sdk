from calculator import Calculator

calc = Calculator()

numbers = [(10, 5), (7, 2), (6, 0)]

for a, b in numbers:
    print(f"{a} + {b} = {calc.add(a,b)}")
    print(f"{a} - {b} = {calc.subtract(a,b)}")
    print(f"{a} * {b} = {calc.multiply(a,b)}")
    try:
        print(f"{a} / {b} = {calc.divide(a,b)}")
    except ValueError as e:
        print(f"Error: {e}")

        