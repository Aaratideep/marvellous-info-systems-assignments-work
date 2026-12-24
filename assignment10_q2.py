def Sum(No):
    Ans = 0

    for i in range(1, No + 1):
        Ans = Ans + i

    return Ans

def main():
    No = int(input("Enter a number: "))

    Ret = Sum(No)

    print("Sum is:", Ret)

if __name__ == "__main__":
    main()