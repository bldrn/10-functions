def argument(*args):
    odd = []
    even = []

    for num in args:
        if num % 2 != 0:
            odd.append(num)
        else:
            even.append(num)

    return odd, even


print(argument(1, 2, 3, 4, 5, 6, 7))


        
        
        