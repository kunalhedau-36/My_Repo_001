import random

print("======= Coin Toss Simulator =======")

heads = 0
tails = 0

while True:
    toss = input("Press Enter to toss the coin ...")

    result = random.choice(["Heads", "Tails"])
    print(f"The coin landed on {result}!")

    if result == "Heads":
        heads +=1
    else:
        tails +=1

        print("Heads:", heads)
        print("Tails:", tails)

        again = input("Do you want to challenge your luck again? (yes/no): ")
        if again.lower() != "yes":
            break

        print("\n ======= Results of your challenge to your luck =======")
        print("Total Heads:", heads)
        print("Total Tails:", tails)
        print("Total Tosses:", heads + tails)

        print("\nThank you for playing the Coin Toss Simulator! ")
        print("Visit us agin for challenging your luck and testing your fate!")
        print("See you soon!")
        