from calc_parser import calc, Calculator
assert calc("2 + 3") == 5
assert calc("2 + 3 * 4") == 14
assert calc("(2 + 3) * 4") == 20
assert calc("2 ** 3") == 8
assert abs(calc("sqrt(16)") - 4) < 0.01
assert abs(calc("sin(0)")) < 0.01
assert calc("-5 + 3") == -2
c = Calculator()
c.evaluate("x = 10")
assert c.evaluate("x + 5") == 15
assert abs(calc("pi") - 3.14159) < 0.01
print("calc_parser tests passed")
