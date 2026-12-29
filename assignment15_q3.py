odd = lambda x: x % 2 != 0

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = list(filter(odd, numbers))

    print("Odd numbers:", result)


if __name__ == "__main__":
    main()