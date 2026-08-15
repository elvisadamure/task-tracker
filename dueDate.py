from datetime import datetime

def greet(name):
    print(f"Hello, {name}!")

def add_task(title, due_date):
    return {"title": title, "due_date": due_date, "done": False}

def is_overdue(task):
    due = datetime.strptime(task["due_date"], "%Y-%m-%d")
    return due < datetime.now() and not task["done"]

greet("world")
task = add_task("Finish git course", "2026-08-20")
print(f"Task '{task['title']}' overdue? {is_overdue(task)}")