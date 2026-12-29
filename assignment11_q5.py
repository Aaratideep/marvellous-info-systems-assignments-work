def main():
    no=int(input("Enter a number: "))
    temp=no
    sum=0
    while no>0:
        digit=no%10
        sum=sum*10+digit
        no=no//10
    
    

    if (temp==sum):
        print("The number is a palindrome.")

    

if __name__ == "__main__":
    main()