def sum_of_numbers(*args):
    total=0
    for num in args:
        total +=num
    return total
result=sum_of_numbers(10,20,30,40)
print("sum of numbers:",result)
