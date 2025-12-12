"""Data models for the Quiz Application"""

class Question:
    """Represents a single quiz question"""
    
    def __init__(self, text, options, correct_answer_index):
        self.text = text
        self.options = options
        self.correct_answer_index = correct_answer_index
    
    def is_correct(self, answer_index):
        """Check if the given answer index is correct"""
        return answer_index == self.correct_answer_index
    
    def get_correct_answer(self):
        """Get the correct answer text"""
        return self.options[self.correct_answer_index]

class Quiz:
    """Represents a complete quiz with questions and scoring"""
    
    def __init__(self, category, questions):
        self.category = category
        self.questions = questions
        self.user_answers = []
        self.completed = False
    
    def submit_answer(self, question_index, answer_index):
        """Submit an answer for a specific question"""
        if len(self.user_answers) <= question_index:
            self.user_answers.extend([None] * (question_index + 1 - len(self.user_answers)))
        self.user_answers[question_index] = answer_index
    
    def get_score(self):
        """Calculate the current score"""
        correct = 0
        for i, answer in enumerate(self.user_answers):
            if answer is not None and i < len(self.questions):
                if self.questions[i].is_correct(answer):
                    correct += 1
        return correct
    
    def get_total_questions(self):
        """Get total number of questions"""
        return len(self.questions)
    
    def get_percentage(self):
        """Get percentage score"""
        if self.get_total_questions() == 0:
            return 0
        return (self.get_score() / self.get_total_questions()) * 100
    
    def is_complete(self):
        """Check if all questions have been answered"""
        return len(self.user_answers) > len(self.questions)
    
    def get_results(self):
        """Get detailed quiz results"""
        results = {
            'category': self.category,
            'total_questions': self.get_total_questions(),
            'correct_answers': self.get_score(),
            'percentage': self.get_percentage(),
            'details': []
        }
        
        for i, question in enumerate(self.questions):
            user_answer_index = self.user_answers[i] if i < len(self.user_answers) else None
            user_answer_text = question.options[user_answer_index] if user_answer_index is not None else "No answer"
            is_correct = question.is_correct(user_answer_index) if user_answer_index is not None else False
            
            results['details'].append({
                'question': question.text,
                'user_answer': user_answer_text,
                'correct_answer': question.get_correct_answer(),
                'is_correct': is_correct
            })
        
        return results