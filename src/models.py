class Question:
    def __init__(self, question_id, parent_id, from_user_id, to_user_id, text="", answer=""):
        self.question_id = question_id
        self.parent_id = parent_id
        self.from_user_id = from_user_id
        self.to_user_id = to_user_id
        self.text = text
        self.answer = answer

    @staticmethod
    def from_list(lst):
        return Question(*lst)

    def to_list(self):
        return [self.question_id,
                self.parent_id,
                self.from_user_id,
                self.to_user_id,
                self.text,
                self.answer]

class User:
    def __init__(self, user_id, user_name, password, email, allow_anonymous):
        self.user_id = user_id
        self.user_name = user_name
        self.password = password
        self.email = email
        self.allow_anonymous = allow_anonymous

    @staticmethod
    def from_list(lst):
        return User(*lst)

    def to_list(self):
        return [self.user_id,
                self.user_name,
                self.password,
                self.email,
                self.allow_anonymous]
