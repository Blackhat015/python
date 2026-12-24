def factorial():
    n = int(input("Enter Number: "))
    f = 1
    for i in range(1, n + 1):
        f = f * i
    print("factorail is :", f)

def main():
    factorial()

if __name__ == "__main__":
    main()
