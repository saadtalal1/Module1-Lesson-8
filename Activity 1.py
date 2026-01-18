name=input("What is your name?")
medical_cause=input("Do you have a medical cause?").lower()
if medical_cause=="yes":
    print(name,"You are allowed to take the exam.")
elif medical_cause=="no":
    attendance=int(input("How much is your attendance"))
    if attendance>=75:
        print(name,"you are allowed to take the exam.")
    else:
        print("You are not allowed to take the exam.")