def simple_decorator(func):
    def wrapper():
        print("before function call")
        func()
        print("after funtion call")
    return wrapper
@simple_decorator
def say_hello():
    print("hello!")
say_hello()

