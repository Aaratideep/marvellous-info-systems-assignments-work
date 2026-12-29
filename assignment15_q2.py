even = lambda x: x % 2 == 0

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = list(filter(even, numbers))

    print("Even numbers:", result)


if __name__ == "__main__":
    main()