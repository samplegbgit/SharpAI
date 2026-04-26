def solve(expr):
    try:
        return eval(expr)
    except:
        return "Invalid expression"