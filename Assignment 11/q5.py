def palindrome():
    n = input("Enter Number: ")
    rev = ""
    for i in n:
        rev = i + rev
    print("reverse order", rev)

    if n == rev:
        print("is palindrome",n)
    else:
        print("not palindrome",n)
        
        
        
        
        
def main():
    palindrome()

if __name__ == "__main__":
    main()
