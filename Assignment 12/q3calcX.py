from calc import Addition,Substraction
from calc import Multiplication,Division
def main():
    A = int(input("enter first number : "))
    B = int(input("enter second number : "))

    Ans = Addition(A,B)
    print("Addition is : ",Ans)
    
    Ans = Substraction(A,B)
    print("Substraction is : ",Ans)
    
    
    Ans = Multiplication(A,B)
    print("Multiplication is : ",Ans)
        
        
    Ans = Division(A,B)
    print("Division is : ",Ans)


if __name__ == "__main__":
    main()
