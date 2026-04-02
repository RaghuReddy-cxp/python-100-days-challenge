#file based quiz
def quiz():
    score = 0
    total = 0
    try:
        with open("questions.txt" ,"r") as f:
            for line in f:
                total += 1
                question,answer = line.strip().split("|")
                user_input = input("Enter your answer:")

                if user_input.lower() == answer.lower():
                    print("correct answer")
                    score += 1
                else:
                    print("Wrong answer! correct answer is :",answer)

            print("Quiz finished")
            print(f"your score {score} / {total}")
            percentage = score/total * 100
            print(f"percentage: {percentage}")
    except FileNotFoundError:
        print("File not found")
