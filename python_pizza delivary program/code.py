a=str(input("what is the size of the pizza u want\n S for small\n M for medium\n L for large"))
b=str(input("u want peparoni in ur pizza?\n Y for yes\n N for no"))
c=str(input("u want extra chease?\n Y for yes\n N for no"))
price_S=15
price_M=30
price_L=60
extra_cheese=5
peparoni=5
if(a=="S"):
    if(b=="Y"):
        if(c=="Y"):
            print("the pizza of small size")