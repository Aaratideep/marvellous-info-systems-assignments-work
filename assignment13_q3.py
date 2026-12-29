def main():
    no=int(input("Enter a number: "))
    sum=0
    for i in range(1,no):
        if(no%i==0):
            sum=sum+i
    if(sum==no):
        print("The number is a perfect number.")
    else:
        print("The number is not a perfect number.")

if __name__ == "__main__":
    main()