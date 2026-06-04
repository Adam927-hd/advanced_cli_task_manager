import argparse
from task_manager.core import add_task, list_tasks, delete_task
from task_manager.logger import setup_logger

logger = setup_logger()


def main():
    parser = argparse.ArgumentParser(description="CLI Task Manager")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add Task
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", type=str, help="Task description")
    add_parser.add_argument(
        "--priority",
        choices=["low", "medium", "high"],
        default="medium",
        help="Task priority (default: medium)",
    )

    # List Tasks
    subparsers.add_parser("list", help="List all tasks")

    # Delete Task
    delete_parser = subparsers.add_parser("delete", help="Delete a task by ID")
    delete_parser.add_argument("id", type=int, help="Task ID to delete")

    args = parser.parse_args()

    if args.command == "add":
        task = add_task(args.description, args.priority)
        print(f"Task added: [#{task['id']}] {task['description']} (priority: {task['priority']})")

    elif args.command == "list":
        tasks = list_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            print(f"{'ID':<5} {'Priority':<10} {'Done':<6} Description")
            print("-" * 50)
            for t in tasks:
                done = "yes" if t["done"] else "no"
                print(f"{t['id']:<5} {t['priority']:<10} {done:<6} {t['description']}")

    elif args.command == "delete":
        success = delete_task(args.id)
        if success:
            print(f"Task #{args.id} deleted.")
        else:
            print(f"Task #{args.id} not found.")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
