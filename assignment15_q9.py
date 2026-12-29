from functools import reduce

multiply = lambda x, y: x * y

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = reduce(multiply, numbers)

    print("Product:", result)


if __name__ == "__main__":
    main()