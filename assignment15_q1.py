square = lambda x: x * x

def main():
    numbers = list(map(int, input("Enter numbers: ").split()))

    result = list(map(square, numbers))

    print("Squares:", result)


if __name__ == "__main__":
    main()