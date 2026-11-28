from calc import calc

assert calc(2, "+", 3) == 5
assert calc(5, "-", 7) == -2
assert calc(4, "*", 2.5) == 10
assert calc(1, "/", 4) == 0.25
print("ok")
