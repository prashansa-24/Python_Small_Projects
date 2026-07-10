import random

print("Let's play Rock Paper Scissors !!")

while True:
    
    user = input ("Enter your weapon: \"Rock\", \"Paper\" or \"Scissors\"?")
    system = random.choice(["Rock", "Paper", "Scissors"])
    
    print("the user weapon is: " + user)
    print("the system weapon is: " + system)
    
    if user == system:
        print("its a Tie !!")
        
    elif (user == "Rock" and system == "Scissors") or \
         (user == "Paper" and system == "Rock") or \
         (user == "Scissors" and system == "Paper"):
        print("The User wins the Battle !!")
        
    else:
        print("The System wins the Battle !!")
    
    play_again = input("Do you want to play Again? (yes/no):")
    
    if play_again.lower() != "yes":
        break