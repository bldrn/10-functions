def sum_numbers(iterations=5):
    total_sum = 0
        for i in range(iterations):
        while True:
                     try:
                num = float(input(f"შეიყვანეთ რიცხვი ({i + 1}/{iterations}): "))
                total_sum += num
                break
            except ValueError:
                print("გთხოვთ, შეიყვანოთ ვალიდური რიცხვი!")
 return total_sum

