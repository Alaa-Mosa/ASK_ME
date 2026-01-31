from .managers import UsersManager, QuestionsManager
from .models import User
from .utils import show_menu, input_int
import getpass

def main():
    users_manager = UsersManager()
    questions_manager = QuestionsManager()

    choices = [
        "Login",
        "Sign Up",
        "Exit"
    ]

    while True:
        print("\n--- Main Menu ---")
        option = show_menu(choices)

        if option == 1:
            username = input("Username: ")
            password = getpass.getpass("Password: ")
            user = next((u for u in users_manager.users if u.user_name == username and u.password == password), None)
            if user:
                print(f"Welcome {username}!")
                user_menu(user, users_manager, questions_manager)
            else:
                print("Invalid username or password.")
        elif option == 2:
            uname = input("Username: ")
            pwd = getpass.getpass("Password: ")
            email = input("Email: ")
            anon = input_int("Allow anonymous questions? (0/1): ", 0, 1)
            user = User(str(len(users_manager.users)+1), uname, pwd, email, str(anon))
            users_manager.save_user(user)
            print("User registered!")
        else:
            print("Exiting...")
            break

def user_menu(user, users_manager, questions_manager):
    choices = [
        "Print questions to me",
        "Print questions from me",
        "Ask question",
        "Answer question",
        "Delete question",
        "Feed",
        "Logout"
    ]
    while True:
        print("\n--- User Menu ---")
        option = show_menu(choices)

        if option == 1:
            questions_manager.print_to_questions(user)
        elif option == 2:
            questions_manager.print_from_questions(user)
        elif option == 3:
            questions_manager.ask_question(user, users_manager)
        elif option == 4:
            questions_manager.answer_question(user)
        elif option == 5:
            questions_manager.delete_question(user)
        elif option == 6:
            questions_manager.list_feed()
        else:
            print("Logging out...")
            break

if __name__ == "__main__":
    main()
