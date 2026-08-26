class QuizBrain:

    # __init__ runs automatically when we create a QuizBrain object.
    #
    # question_list will be the list of Question objects
    # that we created earlier (question_bank).
    def __init__(self, question_list):

        # Start at question index 0.
        self.question_number = 0

        # Save the list of questions inside this object.
        self.question_list = question_list

        # The player starts with a score of 0.
        self.score = 0


    # This method checks if there are questions remaining.
    def still_has_questions(self):

        # len(self.question_list) = total number of questions.
        #
        # If our current question number is smaller than
        # the total number of questions, there are still
        # questions left.
        if self.question_number < len(self.question_list):
            return True
        else:
            return False


    # This method asks the user the next question.
    def next_question(self):

        # Get the current Question object from the list.
        #
        # Example:
        # self.question_list[0]
        # gets the first Question object.
        current_question = self.question_list[self.question_number]

        # Increase the question number by 1.
        #
        # += 1 means:
        # self.question_number = self.question_number + 1
        self.question_number += 1

        # Ask the user the question.
        #
        # current_question.text gets the text attribute
        # from the Question object.
        user_answer = input(
            f"{self.question_number}: "
            f"{current_question.text} (True/False): "
        )

        # Send the user's answer AND the correct answer
        # to the check_answer method.
        #
        # current_question.answer contains the correct answer.
        self.check_answer(user_answer, current_question.answer)


    # This method compares the user's answer
    # with the correct answer.
    def check_answer(self, user_answer, correct_answer):

        # .lower() converts text to lowercase.
        #
        # So "TRUE", "True" and "true"
        # are all treated as the same answer.
        if user_answer.lower() == correct_answer.lower():

            # If correct, increase the score by 1.
            self.score += 1

            print("you got it right")

        else:
            print("thats wrong")

        # Tell the user what the correct answer was.
        print(f"The correct answer was: {correct_answer}.")

        # Display the score.
        #
        # Example:
        # your current score is: 3/5
        print(
            f"your current score is: "
            f"{self.score}/{self.question_number}"
        )

        # Print a blank line to make the quiz easier to read.
        print("\n")