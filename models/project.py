class Project:
    _id_counter = 1

    def __init__(self, title, user_name, description="", due_date=None):
        self.id = Project._id_counter
        Project._id_counter += 1

        self.title = title
        self.user_name = user_name
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "user_name": self.user_name,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks]
        }