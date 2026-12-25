def reverse():
    n = input("Enter Number: ")
    rev = ""
    for i in n:
        rev = i + rev
    print("reverse order", rev)

def main():
    reverse()

if __name__ == "__main__":
    main()
