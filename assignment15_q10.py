even = lambda x: x % 2 == 0

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = list(filter(even, numbers))

    print("Count of even numbers:", len(result))


if __name__ == "__main__":
    main()