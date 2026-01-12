def allow_positive(func):
    def wrapper(num):
        if num<=0:
            print("error:only positive number are allowed:")
            return
        return func(num)
    return wrapper
@allow_positive
def square(number):
    print(f"square of{number}is{number**2}")
square(5)
square(-3)
