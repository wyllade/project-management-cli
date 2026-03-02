import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data
from rich.table import Table
from rich.console import Console

console = Console()


def add_user(args):
    data = load_data()
    user = User(args.name, args.email)
    data["users"].append(user.to_dict())
    save_data(data)
    console.print(f"[green]User {args.name} added successfully.[/green]")


def list_users(args):
    data = load_data()
    table = Table(title="Users")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")

    for user in data["users"]:
        table.add_row(str(user["id"]), user["name"], user["email"])

    console.print(table)


def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers()

    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    list_user_parser = subparsers.add_parser("list-users")
    list_user_parser.set_defaults(func=list_users)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()