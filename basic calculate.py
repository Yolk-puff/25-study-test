def calc(op, x, y):
    return op(x, y)  # return or print?


def get_op(op_name):
    if op_name == "add":
        return lambda x, y: x + y
    if op_name == "sub":
        return lambda x, y: x - y
    if op_name == "mul":
        return lambda x, y: x * y
    if op_name == "div":
        return lambda x, y: x / y
    if op_name == "pow":
        return lambda x, y: x**y
    if op_name == "max":
        return lambda x, y: max(x, y)
    if op_name == 'pretty_div':
        return lambda x, y: x // y