# Study Tracker: Personal Project
study_db = {
    1: {"name": "Software Engineering", "status": "In Progress"},
    2: {"name": "Database Design", "status": "In Progress"}
}

def view_all():
    for id, info in study_db.items():
        print(f"ID: {id} | Subject: {info['name']} | Status: {info['status']}")

if __name__ == "__main__":
    print("Welcome to your Study Tracker!")
    view_all()