import os
import json
import requests

class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, username, email):
        self.users.append({
            "username": username,
            "email": email
        })

    def get_user(self, username):
        for user in self.users:
            if user["username"] == username:
                return user
        return None

def process_data():
    manager = UserManager()

    for i in range(50):
        manager.add_user(
            f"user{i}",
            f"user{i}@company.com"
        )

    return manager.users

if __name__ == "__main__":
    data = process_data()
    print(json.dumps(data, indent=4))