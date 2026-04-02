# basic quiz application
def Quiz(questions):
    score = 0
    for q in questions:
        print("\n" + q['question'])
        for option in q['options']:
            print(option)

        answer = input("Enter your answer (A/B/C/D):").upper()

        if answer == q['answer']:
            score += 1
        else:
            print("Wrong Answer")
            print("Correct answer is :",q['answer'])

    print("\n Quiz finished!")
    print("Your score :",score, "/", len(questions))

questions = [
    {
        "question":"1.What is the out of : print(2 ** 3)?",
        "options":["A.6","B.8","C.9","D.5"],
        "answer":"B"
    },
{
        "question": "2. Which data type is immutable?",
        "options": ["A. List", "B. Set", "C. Dictionary", "D. Tuple"],
        "answer": "D"
    },
    {
        "question": "3. Which keyword is used to define a function?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B"
    }
]

Quiz(questions)