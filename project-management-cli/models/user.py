from models.base import BaseModel

class Person(BaseModel):
    """
    Parent class to demonstrate inheritance.
    """

    def __init__(self, name, email):
        super().__init__()
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email


class User(Person):
    """
    User class inherits from Person.
    """

    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects]
        }