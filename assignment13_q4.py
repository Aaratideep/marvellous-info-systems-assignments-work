def main():
    no = int(input("Enter a number: "))
    binary = ""

    while no > 0:
        digit = no % 2
        binary = str(digit) + binary
        no = no // 2

    print("Binary equivalent:", binary)


if __name__ == "__main__":
    main()