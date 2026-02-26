# Simple Quiz Application

questions = [
    {
        "question": "Python extention",
        "options": ["A. phy", "B. .phy", "C. py", "D. .py"],
        "answer": "D"
    },
    {
        "question": "2. Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. JavaScript", "D. C++"],
        "answer": "C"
    },
    {
        "question": "3. Who developed Python?",
        "options": ["A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Bjarne Stroustrup"],
        "answer": "C"
    }
]
import time

score = 0
time_limit = 5

print(" Welcome to the Quiz\n")

quiz_start = time.time()

for q in questions:
    print(q["question"])
    for opt in q["options"]:
        print(opt)
    start_time = time.time()
    
    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    end_time = time.time()
    time_taken = end_time - start_time

    if time_taken > time_limit:
        print("Time Up! You took", round(time_taken, 2), "seconds\n")
        continue
    
    if user_answer == q["answer"]:
        print(" Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is", q["answer"], "\n")


quiz_end = time.time()
total_time = quiz_end - quiz_start

print(" Quiz Finished!")
print("Your Score:", score, "/", len(questions))
print("total time taken",round(total_time,2),"seconds")

if score == 3 and total_time <= 5:
    print("amezing score  and amezing timeing")
elif score == 3 and total_time <= 10:
    print("good score and good timeing")
else :
    print("better luck next time")

    again = input("\nDo you want to play again? (Y/N): ").upper()
    if again != "Y":
        print(" Thanks for playing!")

    
