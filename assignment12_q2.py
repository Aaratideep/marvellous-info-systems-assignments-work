def main():
    no=int(input("enter a number: "))
    fact=1
    while no>0:
        fact=fact*no
        no=no-1
    print("The factorial of the number is:",fact)
if __name__ == "__main__":
    main()