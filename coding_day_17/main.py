from quiz_game_start import Question
from data import question_data
from quiz_brain import quizbrain

question_bank = []
for question in question_data:
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

quiz = quizbrain(question_bank)
while quiz.still_have_question():
    quiz.next_question()