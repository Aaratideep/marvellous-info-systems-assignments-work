check = lambda x: x % 3 == 0 and x % 5 == 0

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = list(filter(check, numbers))

    print("Numbers:", result)


if __name__ == "__main__":
    main()