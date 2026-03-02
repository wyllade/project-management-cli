class Task:
    _id_counter = 1

    def __init__(self, title, assigned_to=None, status="Pending"):
        self.id = Task._id_counter
        Task._id_counter += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = status

    def complete(self):
        self.status = "Completed"

    def to_dict(self):
        return self.__dict__