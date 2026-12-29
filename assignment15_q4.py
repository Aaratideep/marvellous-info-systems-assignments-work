from functools import reduce

add = lambda x, y: x + y

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = reduce(add, numbers)

    print("Addition:", result)


if __name__ == "__main__":
    main()