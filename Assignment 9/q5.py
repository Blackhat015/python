def Div():
    n=int(input("Enter Number : "))
    if n % 3 == 0 and n % 5 == 0:
        print("number is Divisible 3 and 5 : ",n)
    else:
        print("value2 is not Divisible 3 and 5 : ",n)
        
def main():
    Div()
    
if __name__ == "__main__":
    main()