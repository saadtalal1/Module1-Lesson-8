units=int(input("Please enter the amount of units consumed by the user: "))
if units<=50:
    print("your cost will be",(units*2.6+25))
elif 50<units<=100:
    print("your cost will be",(units*3.25+35))
elif 100<units<=200:
    print("your cost will be",(units*5.26+45))
else:
    print("your cost will be",(units*8.45+75))    