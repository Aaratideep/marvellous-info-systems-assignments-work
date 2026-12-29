def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a,b):
    return a*b

def div(a,b):
    return a/b
def main():
    no1=int(input("enter number"))
    no2=int(input("enter number"))
    print("addition=",add(no1,no2))
    print("subraction=",sub(no1,no2))
    print("multiplication=",mul(no1,no2))
    print("division=",div(no1,no2))

if __name__ == "__main__":
    main()