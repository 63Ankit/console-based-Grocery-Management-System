class User:
    def __init__(self, username, password, email, mobile, role='user'):
        self.username = username
        self.password = password
        self.email = email
        self.mobile = mobile
        self.role = role