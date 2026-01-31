import os
import uuid
from .models import User, Question
from .utils import read_file_lines, write_file_lines, input_int

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

USERS_FILE = os.path.join(DATA_DIR, "users.txt")
QUESTIONS_FILE = os.path.join(DATA_DIR, "questions.txt")
DUMMY_JSON = os.path.join(DATA_DIR, "dummy_data.json")

class UsersManager:
    def __init__(self, filepath=USERS_FILE):
        self.filepath = filepath
        self.users = []
        self.load()

    def load(self):
        lines = read_file_lines(self.filepath)
        self.users = [User.from_list(line.split("|")) for line in lines]

    def save_user(self, user):
        self.users.append(user)
        write_file_lines(self.filepath, ["|".join(user.to_list())], append=True)

    def list_users(self):
        for user in self.users:
            print(f"ID: {user.user_id} | Name: {user.user_name}")

class QuestionsManager:
    def __init__(self, filepath=QUESTIONS_FILE):
        self.filepath = filepath
        self.questions = []
        self.load()

    def load(self):
        lines = read_file_lines(self.filepath)
        self.questions = [Question.from_list(line.split("|")) for line in lines]

    def save(self):
        lines = ["|".join(q.to_list()) for q in self.questions]
        write_file_lines(self.filepath, lines, append=False)

    def print_to_questions(self, user: User):
        for q in self.questions:
            if q.to_user_id == user.user_id:
                print(f"From {q.from_user_id}: {q.text} | Answer: {q.answer}")

    def print_from_questions(self, user: User):
        for q in self.questions:
            if q.from_user_id == user.user_id:
                print(f"To {q.to_user_id}: {q.text} | Answer: {q.answer}")

    def ask_question(self, from_user: User, users_manager: UsersManager):
        users_manager.list_users()
        to_id = input_int("Enter recipient user ID: ")
        text = input("Enter question text: ")
        question_id = str(uuid.uuid4())
        q = Question(question_id, None, from_user.user_id, str(to_id), text)
        self.questions.append(q)
        self.save()
        print("Question asked!")

    def answer_question(self, user: User):
        self.print_to_questions(user)
        qid = input("Enter question ID to answer: ")
        for q in self.questions:
            if q.question_id == qid:
                q.answer = input("Enter your answer: ")
                self.save()
                print("Answer saved!")
                return
        print("Question not found.")

    def delete_question(self, user: User):
        self.print_to_questions(user)
        qid = input("Enter question ID to delete: ")
        self.questions = [q for q in self.questions if q.question_id != qid or q.to_user_id != user.user_id]
        self.save()
        print("Question deleted.")

    def list_feed(self):
        print("---- Feed ----")
        for q in self.questions:
            if q.answer:
                print(f"{q.from_user_id} -> {q.to_user_id}: {q.text} | Answer: {q.answer}")
