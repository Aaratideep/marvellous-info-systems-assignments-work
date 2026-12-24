def Factorial(No):
    Ans = 1

    for i in range(1, No + 1):
        Ans = Ans * i

    return Ans

def main():
    No = int(input("Enter a number: "))

    Ret = Factorial(No)

    print("Factorial is:", Ret)

if __name__ == "__main__":
    main()