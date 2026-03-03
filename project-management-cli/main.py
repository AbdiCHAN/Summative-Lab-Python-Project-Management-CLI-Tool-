import argparse
from services.manager import ProjectManager

def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command")

    add_user = subparsers.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    list_users = subparsers.add_parser("list-users")

    add_project = subparsers.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", required=True)
    add_project.add_argument("--due", required=True)

    add_task = subparsers.add_parser("add-task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--assigned", required=True)

    args = parser.parse_args()
    manager = ProjectManager()

    if args.command == "add-user":
        manager.create_user(args.name, args.email)
    elif args.command == "list-users":
        manager.list_users()
    elif args.command == "add-project":
        manager.add_project(args.user, args.title, args.description, args.due)
    elif args.command == "add-task":
        manager.add_task(args.project, args.title, args.assigned)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()