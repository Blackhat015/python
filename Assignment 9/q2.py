def checkSmallerGreater(value1,value2):
   
    if value1>value2:
        print("1st number is greater : ",value1)
    else:
        print("value2 is greater : ",value2)
        
def main():
    
    num1=int(input("Enter 1st Number : "))
    num2=int(input("Enter 2nd Number : "))
    checkSmallerGreater(num1,num2)
    
if __name__ == "__main__":
    main()