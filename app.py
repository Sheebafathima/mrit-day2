print("Welcome to the Git Project 🚀")

def greet(name):
    return f"Hello, {name}!"

def login(username, password):
    if username == "admin" and password == "1234":
        return "Login successful"
    return "Invalid credentials"

def add_task(task):
    return f"Task '{task}' added successfully"

def send_notification(message):
    return f"Notification sent: {message}"