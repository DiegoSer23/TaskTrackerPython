import argparse
from tasktracker.tasktracker import TaskTracker

def main():
    tasktracker = TaskTracker()
    parser = argparse.ArgumentParser(description="Task Tracker CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    add_task_parser = subparsers.add_parser('add', help='Add a new task')
    add_task_parser.add_argument('description', type=str, help='Description of the task')
    add_task_parser.set_defaults(func=lambda args: tasktracker.add_task(args.description))

    update_task_parser = subparsers.add_parser('update', help='Update an existing task')
    update_task_parser.add_argument('id', type=int, help='ID of the task to update')
    update_task_parser.add_argument('description', type=str, help='New description of the task')
    update_task_parser.set_defaults(func=lambda args: tasktracker.update_task(args.id, args.description))

    delete_task_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_task_parser.add_argument('id', type=int, help='ID of the task to delete')
    delete_task_parser.set_defaults(func=lambda args: tasktracker.delete_task(args.id))

    markprog_task_parser = subparsers.add_parser('mark-in-progress', help='Mark a task status as in-progress')
    markprog_task_parser.add_argument('id', type=int, help='ID of the task to mark as in-progress')
    markprog_task_parser.set_defaults(func=lambda args: tasktracker.mark_task("mark-in-progress", args.id))

    markdone_task_parser = subparsers.add_parser('mark-done', help='Mark a task status as done')
    markdone_task_parser.add_argument('id', type=int, help='ID of the task to mark as done')
    markdone_task_parser.set_defaults(func=lambda args: tasktracker.mark_task("mark-done", args.id))

    list_task_parser = subparsers.add_parser('list', help='List all tasks')
    list_task_parser.add_argument('--status', type=str, choices=['to-do', 'in-progress', 'done'], help='Filter tasks by status')
    list_task_parser.set_defaults(func=lambda args: tasktracker.list_tasks(args.status))

    # Parse arguments and dispatch to the selected command
    args = parser.parse_args()
    if hasattr(args, 'func') and callable(args.func):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
    