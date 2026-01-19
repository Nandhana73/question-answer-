questions = [
    {
        "question": "What is the capital of India?",
        "options": ["a) Delhi", "b) Mumbai", "c) Chennai", "d) Kolkata"],
        "answer": "a"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["a) Python", "b) Java", "c) HTML", "d) C"],
        "answer": "c"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["a) //", "b) #", "c) <!-- -->", "d) **"],
        "answer": "b"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (a/b/c/d): ")

    if user_answer == q["answer"]:
        print("✅ Correct")
        score += 1
    else:
        print("❌ Wrong")

print("\n🎯 Quiz Completed")
print("Your score:", score, "/", len(questions))