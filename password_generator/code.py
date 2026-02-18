import random
a=['a','b' ,'c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','u','x','y','z']
b=['!','@','#','$','%','^','&','*','(',')','_','+','-','=','{','[','}',']',':',';','>','.','<',',','?','/','|',]
c=[1,2,3,4,5,6,7,8,9]
n=0
password=""
rangee=int(input("enter password length :- "))
while(n<rangee):
    d=random.randint(1,3)
    if(d==1):
        password=password+(random.choice(a))
    elif(d==2):
        password+=(random.choice(b))
    else:
        password+=(str(random.choice(c)))  
    n=n+1
    # print( "grr")
password=str(password)
print(password)