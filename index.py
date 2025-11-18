# Simple Quiz App

# list of questions
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. London", "B. Paris", "C. Rome", "D. Madrid"],
        "answer": "B"
    },
    {
        "question": "Which programming language is this quiz written in?",
        "options": ["A. Python", "B. Java", "C. C++", "D. JavaScript"],
        "answer": "A"
    },
    {
        "question": "What is 5 + 7?",
        "options": ["A. 10", "B. 11", "C. 12", "D. 13"],
        "answer": "C"
    }
]

score = 0

print("🎓 Welcome to the Quiz Game!\n")

for q in questions:
    print(q["question"])
    for opt in q["options"]:
        print(opt)
    answer = input("Enter your answer (A, B, C, D): ").upper()

    if answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer is {q['answer']}\n")

print(f"🎯 You got {score} out of {len(questions)} correct!")