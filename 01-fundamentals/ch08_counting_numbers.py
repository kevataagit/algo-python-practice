
def counting(a, o, b):
    if o == "+":
        return a + b
    elif o == "-":
        return a - b
    elif o == "*":
        return a * b
    elif o == "/":
        if b == 0:
            return "can't / by 0"
        else:
            return a / b
    else:
        return "input isn't valid, try again!"


history = []

while True:
    action = input("choose the option (count / history / delete / exit): ").lower()

    if action == "exit":
        print("bye")
        break

    elif action == "count":
        try:
            a = float(input("enter the first number, please: "))
            o = input("enter the operator, please (+, -, *, /): ")
            b = float(input("enter the second number, please: "))
        except ValueError:
            print("sorry, your input is illegal, try again!")
            continue

        final = counting(a, o, b)
        print(f"this a final count: {a} {o} {b} = {final}")

        # Save only successful calculations
        if o in ["+", "-", "*", "/"] and not (o == "/" and b == 0):
            d = {
                "rumus": f"{a} {o} {b}",
                "final": final
            }
            history.append(d)

    elif action == "history":
        if len(history) == 0:
            print("your history is empty, try to count.")
        else:
            for i, item in enumerate(history, start=1):
                print(i, f"{item['rumus']} = {item['final']}")

    elif action == "delete":
        DAction = input("choose option for delete (all / specific / cancel): ").lower()

        if DAction == "all":
            history.clear()
            print("clear history success")

        elif DAction == "specific":
            if len(history) == 0:
                print("your history is empty, try to count.")
            else:
                for i, item in enumerate(history, start=1):
                    print(i, f"{item['rumus']} = {item['final']}")

                try:
                    spec1 = int(input("choose the number of history to delete: "))
                except ValueError:
                    print("your input isn't valid, try again!")
                    continue

                # Validate index
                if spec1 < 1 or spec1 > len(history):
                    print("your input is out of index")
                else:
                    history.pop(spec1 - 1)
                    print(f"successfully deleted history index-{spec1}")

        elif DAction == "cancel":
            continue

        else:
            print("your input isn't valid, try again!")

    else:
        print("your input isn't valid, try again!")
