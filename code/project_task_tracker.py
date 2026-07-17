from dataclasses import dataclass


@dataclass
class Task:
    identifier: int
    description: str
    completed: bool = False


class TaskTracker:
    def __init__(self):
        self._tasks = []
        self._next_identifier = 1

    def add(self, description: str) -> int:
        description = description.strip()
        if not description:
            raise ValueError("description must not be empty")
        identifier = self._next_identifier
        self._tasks.append(Task(identifier, description))
        self._next_identifier += 1
        return identifier

    def complete(self, identifier: int) -> None:
        for task in self._tasks:
            if task.identifier == identifier:
                task.completed = True
                return
        raise KeyError(identifier)

    def pending(self):
        return [task for task in self._tasks if not task.completed]

    def all_tasks(self):
        return tuple(self._tasks)


def format_task(task):
    state = "done" if task.completed else "pending"
    return f"{task.identifier}: {task.description} ({state})"


tracker = TaskTracker()
first = tracker.add("read chapter")
tracker.add("run tests")
for task in tracker.pending():
    print(format_task(task))
tracker.complete(first)
for task in tracker.all_tasks():
    print(format_task(task))
