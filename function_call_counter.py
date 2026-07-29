def counter(func):
    count = 0

    def wrapper():
        nonlocal count
        count += 1
        print("Function called", count, "time(s)")
        return func()

    return wrapper

@counter
def hello():
    print("Hello!")

hello()
hello()
hello()