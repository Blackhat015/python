def Factors():
    n = int(input("enter a number : "))
    for i in range(1, n + 1):
        if n % i == 0:
            print(i)


def main():
    Factors()
    

if __name__ == "__main__":
    main()

