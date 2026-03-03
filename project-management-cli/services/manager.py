from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data
from rich.console import Console
from rich.table import Table

console = Console()

class ProjectManager:

    def __init__(self):
        self.data = load_data()

    def create_user(self, name, email):
        user = User(name, email)
        self.data["users"].append(user.to_dict())
        save_data(self.data)
        console.print(f"[green]User {name} created successfully![/green]")

    def list_users(self):
        table = Table(title="Users")
        table.add_column("Name")
        table.add_column("Email")

        for user in self.data["users"]:
            table.add_row(user["name"], user["email"])

        console.print(table)

    def add_project(self, user_name, title, description, due_date):
        for user in self.data["users"]:
            if user["name"] == user_name:
                project = Project(title, description, due_date)
                user["projects"].append(project.to_dict())
                save_data(self.data)
                console.print("[green]Project added successfully![/green]")
                return
        console.print("[red]User not found![/red]")

    def add_task(self, project_title, title, assigned_to):
        for user in self.data["users"]:
            for project in user["projects"]:
                if project["title"] == project_title:
                    task = Task(title, assigned_to)
                    project["tasks"].append(task.to_dict())
                    save_data(self.data)
                    console.print("[green]Task added successfully![/green]")
                    return
        console.print("[red]Project not found![/red]")