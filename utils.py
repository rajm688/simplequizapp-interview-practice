"""Utility functions for the Quiz Application"""

def display_welcome():
    """Display welcome message"""
    print("="*50)
    print("        WELCOME TO SIMPLE QUIZ APP")
    print("="*50)
    print("Test your knowledge across different categories!")
    print("Answer multiple choice questions and see your score.")

def display_results(results):
    """Display quiz results in a formatted way"""
    print("\n" + "="*50)
    print("                QUIZ RESULTS")
    print("="*50)
    
    print(f"Category: {results['category'].title()}")
    print(f"Score: {results['correct_answers']}/{results['total_questions']}")
    print(f"Percentage: {results['percentage']:.1f}%")
    
    # Performance message
    percentage = results['percentage']
    if percentage >= 90:
        message = "Excellent! Outstanding performance! 🌟"
    elif percentage >= 80:
        message = "Great job! Very good score! 👍"
    elif percentage >= 70:
        message = "Good work! Above average! 👌"
    elif percentage >= 60:
        message = "Not bad! Room for improvement. 📚"
    else:
        message = "Keep studying! You'll do better next time! 💪"
    
    print(f"\n{message}")
    
    # Ask if user wants to see detailed results
    show_details = get_user_input("\nWould you like to see detailed results? (y/n): ").lower().strip()
    
    if show_details in ['y', 'yes']:
        print("\n" + "-"*50)
        print("DETAILED RESULTS:")
        print("-"*50)
        
        for i, detail in enumerate(results['details'], 1):
            status = "✓ CORRECT" if detail['is_correct'] else "✗ INCORRECT"
            print(f"\nQ{i}: {detail['question']}")
            print(f"Your answer: {detail['user_answer']}")
            print(f"Correct answer: {detail['correct_answer']}")
            print(f"Status: {status}")
    
    print("\n" + "="*50)

def get_user_input(prompt):
    """Get user input with consistent formatting"""
    return input(prompt).strip()

def format_question_display(question_num, total_questions, question_text, options):
    """Format a question for display"""
    output = []
    output.append(f"Question {question_num}/{total_questions}:")
    output.append(question_text)
    output.append("")
    
    for i, option in enumerate(options, 1):
        output.append(f"{i}. {option}")
    
    return "\n".join(output)

def validate_answer_input(user_input, max_options):
    """Validate user answer input"""
    try:
        answer = int(user_input)
        if 1 <= answer <= max_options:
            return answer - 1, None
        else:
            return None, f"Please enter a number between 1 and {max_options}."
    except ValueError:
        return None, "Please enter a valid number."

def calculate_grade_letter(percentage):
    """Calculate letter grade based on percentage"""
    if percentage > 90:
        return 'A'
    elif percentage > 80:
        return 'B'
    elif percentage > 70:
        return 'C'
    elif percentage > 60:
        return 'D'
    else:
        return 'F'