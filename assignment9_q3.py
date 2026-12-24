def Square(No):
    Ans = No * No
    return Ans

def main():
    No = int(input("Enter a number: "))

    Ret = Square(No)

    print("Square is:", Ret)

if __name__ == "__main__":
    main()