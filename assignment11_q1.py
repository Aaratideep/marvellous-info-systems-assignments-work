def prime(no):
    if(no<=1):
        return False
    for i in range(2,no):
        if(no%i==0):
            return False
    return True
def main():
    n=int(input("Enter a number: "))
    if(prime(n)):
        print("The number is a prime number.")
    else:
        print("The number is not a prime number.")

if __name__ == "__main__":
    main()