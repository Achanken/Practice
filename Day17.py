#Quiz App
"""class User:

    def __init__(self, user_id, username,):
        self.id = user_id
        self.username = username
        self.followers = 0
        self.following = 0
    def follow(self, user)
        user.followers += 1
        self.following += 1

user_1 = User("001", "angela")
user_2 = User("002", "jack")
#user_1.id = "001"
#user_1.username = "angela"

print(user_1.followers)

#Initializing attribute
# we use def __init(self) 
#attributed: things the object would have

#note when a function is attached to an object it is called a method
class Car:
    def enter_race_mode():
        self.seats =2 """


class Quiz:
    def __init__(self):
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
                "answer": "C"
            },
            {
                "question": "What is 2 + 2?",
                "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
                "answer": "B"
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Venus"],
                "answer": "B"
            },
            {
                "question": "Who wrote 'To Kill a Mockingbird'?",
                "options": ["A) Harper Lee", "B) Mark Twain", "C) J.K. Rowling", "D) Ernest Hemingway"],
                "answer": "A"
            },
            {
                "question": "What is the largest ocean on Earth?",
                "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
                "answer": "D"
            }
        ]
        self.score = 0

    def ask_questions(self):
        for q in self.questions:
            print(q["question"])
            for option in q["options"]:
                print(option)
            answer = input("Your answer (A/B/C/D): ").strip().upper()
            if answer == q["answer"]:
                print("Correct!\n")
                self.score += 1
            else:
                print(f"Wrong! The correct answer was {q['answer']}.\n")

    def show_score(self):
        print(f"Your final score is: {self.score}/{len(self.questions)}")

if __name__ == "__main__":
    quiz = Quiz()
    quiz.ask_questions()
    quiz.show_score()
