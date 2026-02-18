a=float(input("enter the total amount :- "))
b=int(input("enter the number of ppl to split with :- "))
c=float(input("enter the %of tip u want to give  :- "))
calc=(c*(a/100))/b
calc=round(calc,2)
print(f"the total amount that should be given by each is :- {calc}")
