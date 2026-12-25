def sum():
    n = input("Enter Number: ")
    total = 0
    for i in n:
        total = total + int(i)
    print("Sum:", total)

def main():
    sum()

if __name__ == "__main__":
    main()
