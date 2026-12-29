def main():
    no=int(input("Enter a number: "))
    sum=0
    while no>0:
        digit=no%10
        sum=sum*10+digit
        no=no//10
    print("The reverse of digits is:",sum)

if __name__ == "__main__":
    main()