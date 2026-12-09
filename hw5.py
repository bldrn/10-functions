def recursion(a):
    if a == 1:
     return 1
    else:
     return a + recursion(a - 1)
    
a = int(input(f"შეიყვანეთ რიცხვი : "))
print (recursion(a))