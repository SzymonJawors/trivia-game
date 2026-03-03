import random

questions = {
    "What is the keyword to define a function in Python?": "def",
    "What is the output of 2 ** 3?": "8",
    "What data type is used to store text in Python?": "str",
    "What is the keyword to create a class in Python?": "class",
    "What symbol is used to comment a single line in Python?": "#",
    "What does the len() function return?": "length",
    "What is the output of 10 // 3?": "3",
    "What is the keyword to import a module in Python?": "import",
    "What function is used to get user input in Python?": "input",
    "What is the output of 'Hello' + 'World'?": "HelloWorld"
}

def python_trivia_game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0
    
    selected_questions = random.sample(questions_list, total_questions)
    
    for idx, question in enumerate(selected_questions):
        print(f"{idx + 1}. {question}")
        user_answer = input("Your Answer: ").lower().strip()
        
        correct_answer = questions[question]
        
        if user_answer == correct_answer.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong, the correct answer is {correct_answer}.\n")

    print(f"Game over! Your score is {score}/{total_questions}")
    
    
python_trivia_game()    