#simple voting eligibility system
def voting_eligibility(n): #simple function to define to checking voting eligibility
    try:
        if n < 1:
            raise ValueError("Invalid input")
        elif n > 100:
            raise ValueError("Invalid input")
        elif n < 18:
            print("Not Eligible for voting")
        else:
            print("Eligible for voting")
    except Exception as e:
        print("Error:" , e)

n = int(input("Enter age:"))
voting_eligibility(n)