a=int(input("enter the 1st number:"))
b=int(input("enter the 2nd number:"))
print("choos the operation:")
print("Addition:")
print("sub:")
print("mult:")
print("div:")
operation=input("enter the operations:")
if operation=="+":
    print("result =",a+b)
elif operation=="-":
    print("result =",a-b)
elif operation=="*":
    print("result =",a*b)
elif operation=="/":
    print("result =",a/b)
else:
    print("invalid input:")
    

