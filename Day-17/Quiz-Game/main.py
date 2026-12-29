from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

Questions = []
for question in question_data:
    text = question["text"]
    answer = question["answer"]
    Questions.append(Question(text, answer))
    
quiz = QuizBrain(Questions)

while quiz.still_has_questions:
    quiz.next_question()
    