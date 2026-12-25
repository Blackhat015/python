def Vowel():
    a=input("enter a character : ")

    if a in "aeiouAEIOU":
        print("is Vowel : ",a)
    else:
        print(" is consonant",a)
        

def main():
    Vowel()

if __name__ == "__main__":
    main()
