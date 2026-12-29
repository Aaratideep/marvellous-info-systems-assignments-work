from functools import reduce

minimum = lambda x, y: x if x < y else y

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = reduce(minimum, numbers)

    print("Minimum:", result)


if __name__ == "__main__":
    main()