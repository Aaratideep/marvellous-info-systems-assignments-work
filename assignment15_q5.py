from functools import reduce

maximum = lambda x, y: x if x > y else y

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = reduce(maximum, numbers)

    print("Maximum:", result)


if __name__ == "__main__":
    main()