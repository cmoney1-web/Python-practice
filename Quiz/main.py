# Import the Question class from the question_model.py file
from question_model import Question

# Import the question_data list from the data.py file
from data import question_data

from quiz_brain import QuizBrain


# Create an empty list.
# We will fill this with Question objects.
question_bank = []


# Loop through every question in question_data.
# Each 'question' is a dictionary, for example:
# {"text": "The sky is blue.", "answer": "True"}
for question in question_data:

    # Get the value stored under the "text" key.
    # Example: "The sky is blue."
    question_text = question["text"]

    # Get the value stored under the "answer" key.
    # Example: "True"
    question_answer = question["answer"]

    # Create a new Question object using the text and answer.
    # This calls the __init__ method in the Question class.
    new_question = Question(question_text, question_answer)

    # Add the newly created Question object to question_bank.
    question_bank.append(new_question)

    # Print the original dictionary from question_data.


# Get the first Question object from question_bank.
# [0] means the first item in a Python list.
#
# Then .answer gets the answer attribute from that object.
quiz=QuizBrain(question_bank)

while quiz.still_has_questions():
    quiz.next_question()
    
    
print("Yove completed the quiz")
print(f"your final score was: {quiz.score}/{quiz.question_number}")