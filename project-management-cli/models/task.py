from models.base import BaseModel

class Task(BaseModel):
    def __init__(self, title, assigned_to):
        super().__init__()
        self.title = title
        self.assigned_to = assigned_to
        self._status = "Pending"

    @property
    def status(self):
        return self._status

    def complete(self):
        self._status = "Completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }