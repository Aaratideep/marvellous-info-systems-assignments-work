length = lambda x: len(x) > 5

def main():
    words = input("Enter strings: ").split()

    result = list(filter(length, words))

    print("Strings:", result)


if __name__ == "__main__":
    main()