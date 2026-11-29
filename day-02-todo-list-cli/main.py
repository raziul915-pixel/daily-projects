# Day 02: To-Do List CLI
import argparse
import json
from pathlib import Path

STORE = Path("tasks.json")


def load(path=STORE):
    path = Path(path)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save(tasks, path=STORE):
    Path(path).write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add(tasks, text):
    tasks.append({"id": len(tasks) + 1, "text": text.strip(), "done": False})
    return tasks


def complete(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return True
    return False


def summary(tasks):
    done = sum(1 for task in tasks if task["done"])
    return {"total": len(tasks), "done": done, "open": len(tasks) - done}


def demo():
    tasks = []
    add(tasks, "Write tests")
    add(tasks, "Push repo")
    complete(tasks, 1)
    print(summary(tasks))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Tiny to-do list CLI")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--add", help="Add a task")
    parser.add_argument("--done", type=int, help="Complete a task id")
    parser.add_argument("--file", default=str(STORE))
    args = parser.parse_args(argv)

    tasks = load(args.file)
    if args.demo or (args.add is None and args.done is None):
        demo()
        return 0
    if args.add:
        add(tasks, args.add)
    if args.done is not None and not complete(tasks, args.done):
        parser.error("no task with id %s" % args.done)
    save(tasks, args.file)
    print(summary(tasks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
