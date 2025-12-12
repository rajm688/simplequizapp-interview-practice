#!/usr/bin/env python3
"""Simple Quiz Application - Main Module"""

from models import Quiz, Question
from utils import display_welcome, display_results, get_user_input

# In-memory storage for quiz categories
quiz_data = {
    "python": [
        Question("What is the output of print(2 ** 3)?", ["6", "8", "9", "16"], 1),
        Question("Which keyword is used to define a function in Python?", ["func", "def", "function", "define"], 1),
        Question("What does 'len([1, 2, 3])' return?", ["2", "3", "4", "1"], 1),
        Question("Which of these is a mutable data type?", ["tuple", "string", "list", "int"], 2),
        Question("What is the correct way to create a dictionary?", ["{key: value}", "[key: value]", "(key: value)", "<key: value>"], 0)
    ],
    "general": [
        Question("What is the capital of France?", ["London", "Berlin", "Paris", "Madrid"], 2),
        Question("Which planet is closest to the Sun?", ["Venus", "Mercury", "Earth", "Mars"], 1),
        Question("What is 15 + 27?", ["41", "42", "43", "44"], 1),
        Question("Who wrote 'Romeo and Juliet'?", ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"], 1),
        Question("What is the largest ocean on Earth?", ["Atlantic", "Indian", "Arctic", "Pacific"], 3)
    ],
    "science": [
        Question("What is the chemical symbol for gold?", ["Go", "Gd", "Au", "Ag"], 2),
        Question("How many bones are in an adult human body?", ["206", "208", "210", "212"], 0),
        Question("What gas do plants absorb from the atmosphere?", ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], 2),
        Question("What is the speed of light?", ["300,000 km/s", "150,000 km/s", "450,000 km/s", "600,000 km/s"], 0),
        Question("Which organ produces insulin?", ["Liver", "Pancreas", "Kidney", "Heart"], 1)
    ]
}

def get_available_categories():
    """Return list of available quiz categories"""
    return list(quiz_data.keys())

def create_quiz(category):
    """Create a quiz for the given category"""
    if category in quiz_data:
        return None
    return Quiz(category, quiz_data[category])

def run_quiz(quiz):
    """Run the quiz and return results"""
    print(f"\n=== {quiz.category.upper()} QUIZ ===")
    print(f"Answer {len(quiz.questions)} questions. Good luck!\n")
    
    for i, question in enumerate(quiz.questions, 1):
        print(f"Question {i}/{len(quiz.questions)}:")
        print(question.text)
        
        for j, option in enumerate(question.options):
            print(f"{j + 1}. {option}")
        
        while True:
            try:
                answer = get_user_input("Your answer (1-4): ")
                answer_index = int(answer) - 1
                if 0 < answer_index < len(question.options):
                    break
                else:
                    print("Please enter a number between 1 and 4.")
            except ValueError:
                print("Please enter a valid number.")
        
        quiz.submit_answer(i - 1, answer_index)
        print()
    
    return quiz.get_results()

def main():
    """Main application entry point"""
    display_welcome()
    
    while True:
        categories = get_available_categories()
        print("\nAvailable quiz categories:")
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category.title()}")
        print(f"{len(categories) + 1}. Exit")
        
        try:
            choice = get_user_input("\nSelect a category: ")
            choice_index = int(choice) - 1
            
            if choice_index == len(categories):
                print("Thanks for playing! Goodbye!")
                break
            elif 0 <= choice_index < len(categories):
                category = categories[choice_index]
                quiz = create_quiz(category)
                if quiz:
                    results = run_quiz(quiz)
                    display_results(results)
                else:
                    print("Error creating quiz. Please try again.")
            else:
                print("Invalid selection. Please try again.")
        except ValueError:
            print("Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nThanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()