def main():

    expression = input("expression? ")

    x, y, z = expression.split(" ")

    x = int(x)
    z = int(z)

    if y == "+":
        result = x + z
    elif y == "-":
        result = x - z
    elif y == "*":
        result = x * z
    elif y == "/":
        result = x / z
    else:
        print("Try something else")
        return

    print(f"{result:.1f}")



main()
