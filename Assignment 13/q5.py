def marks():
    print("enter the marks to check grade : ")
    marks=int(input())
    
    
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
            print("First Class")
    elif marks >= 50:
            print("Second Class")
    else:
        print("fail")
    
    
def main():
    marks()
    
    
if __name__ == "__main__":
    main()