def add(a:int,b:int):
    return a+b

def subtract(a:int,b:int):
    return a-b  

def division(a: int, b: int):
    try:
        return a/b
    except ZeroDivisionError as e:
        return "Error: Division by zero is not allowed."
