# Simple todo CLI tool for learning open source collaboration.
# Usage: python main.py add <task> | python main.py list | python main.py done <number>
import sys

todos = []


def add_todo(task):
    todos.append({"task": task, "done": False})
    print("Added: " + task)


def list_todos():
    if not todos:
        print("No todos yet.")
        return
    for index, item in enumerate(todos, start=1):
        mark = "x" if item["done"] else " "
        print(str(index) + ". [" + mark + "] " + item["task"])


def done_todo(number):
    if 1 <= number <= len(todos):
        todos[number - 1]["done"] = True
        print("Done: " + todos[number - 1]["task"])
    else:
        print("Todo number out of range.")


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py add <task> | list | done <number>")
        return
    command = sys.argv[1]
    if command == "add" and len(sys.argv) > 2:
        add_todo(" ".join(sys.argv[2:]))
    elif command == "list":
        list_todos()
    elif command == "done" and len(sys.argv) > 2:
        done_todo(int(sys.argv[2]))
    else:
        print("Usage: python main.py add <task> | list | done <number>")


if __name__ == "__main__":
    main()
