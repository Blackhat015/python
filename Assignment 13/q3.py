def PerfectN():
    print("enter the number to check perfect no : ")
    n = int(input())
    total = 0
    
    
    for i in range(1,n):
        if n % i == 0:
            total = total + i

    if total == n:
        print("yes")
    else:
        print("not")
   
def main():
    PerfectN()
    
    
if __name__ == "__main__":
    main()