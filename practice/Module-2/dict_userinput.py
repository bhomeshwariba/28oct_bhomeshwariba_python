stdata={}

n=int(input("Enter number of pairs:"))

for i in range(n):
    key=input("Enter your key:")
    value=input("Enter your value:")

    stdata[key]=value

print(stdata)