Largest = lambda No1,No2,No3 : No1 if (No1 >= No2 and No1>=No3 )else (No2 if No2 >= No3 else No3 )

No1=int(input("enter first no "))
No2=int(input("enter second no "))
No3=int(input("enter third no "))

ans=Largest(No1,No2,No3)
print("Largest is ",ans)
