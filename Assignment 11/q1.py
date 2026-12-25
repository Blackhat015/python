def Prime():
    n=int(input("Enter Number : "))
    
    if n <=1:
        print("is not prime",n)
        return
    
    for i in range(2,n):
            if n % i ==0:
                print("not prime",n)
                break
    else:
        print("is prime",n)
        
def main():
    Prime()
    
if __name__ == "__main__":
    main()