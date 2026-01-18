transport = input("please enter the mode of transport you want to use? ").lower()

if transport == "car":
    print("Your options are BMW, porsche and audi.")
    car = input("What car would you like to ride on? ").lower()
    
    if car == "BMW":
        print("You can ride on a BMW.")
    elif car == "audi":
        print("You can ride on an audi.")
    else:
        print("You can ride on porsche.")
        
else:
    print("Your options are Ducati, Yamaha and Harley Davidson.")
    bike = input("What bike would you like to ride on? ").lower()
    
    if bike == "ducati":
        print("You can ride on a Ducati.")
    elif bike == "harley davidson":
        print("You can ride on a Harley Davidson.")
    else:
        print("You can ride on Yamaha.")

