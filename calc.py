import operator
import sys

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}


def calc(a: float, op: str, b: float) -> float:
    return OPS[op](a, b)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[2] not in OPS:
        sys.exit("usage: python calc.py <a> <+|-|'*'|/> <b>")
    try:
        print(calc(float(sys.argv[1]), sys.argv[2], float(sys.argv[3])))
    except ValueError:
        sys.exit("error: a and b must be numbers")
    except ZeroDivisionError:
        sys.exit("error: division by zero")
