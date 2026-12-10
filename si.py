# simple-compound
name=str(input("enter the name :"))
p=int(input("enter the principle amount:"))
t=int(input("enter the time in years :"))
r=int(input("enter the rate of percentage:"))
s=(p*t*r)/100
print("simple interest =",s)
print("amount to be paid by person :",p+s)
