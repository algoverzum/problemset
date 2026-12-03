#!/usr/bin/env python3
"""Check that task names in topics/ are consistent and unique.

The Planets import script uses the `name` from task.yaml as the Firestore document ID, and the testcase upload uses the
directory name as the storage path. If these disagree or collide, one problem silently overwrites another.

Checks:
  - the `name` in task.yaml equals the task's directory name
  - no two task directories share a name (even in different topics)
  - (warning only) every task directory is listed in its topic.yaml

Usage: check_task_names.py [path to the topics directory]
"""

import sys
from collections import defaultdict
from pathlib import Path

import yaml


def main() -> int:
    topics_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "topics"
    errors: list[str] = []

    task_dirs: dict[str, list[Path]] = defaultdict(list)
    for task_yaml in sorted(topics_dir.glob("*/*/task.yaml")):
        task_dir = task_yaml.parent
        task_dirs[task_dir.name].append(task_dir)

        name = (yaml.safe_load(task_yaml.read_text(encoding="utf-8")) or {}).get("name")
        if name != task_dir.name:
            errors.append(f"{task_yaml}: name is {name!r}, but the directory is called {task_dir.name!r}")

    for name, dirs in task_dirs.items():
        if len(dirs) > 1:
            errors.append(f"task name {name!r} is used by several directories: " + ", ".join(map(str, dirs)))

    for topic_yaml in sorted(topics_dir.glob("*/topic.yaml")):
        topic = yaml.safe_load(topic_yaml.read_text(encoding="utf-8")) or {}
        problem_ids = {p.get("problem_id") for p in topic.get("problems") or []}
        for task_yaml in sorted(topic_yaml.parent.glob("*/task.yaml")):
            if task_yaml.parent.name not in problem_ids:
                print(f"WARNING: {task_yaml.parent}: task is not listed in {topic_yaml}", file=sys.stderr)

    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if not errors:
        print(f"OK: {sum(map(len, task_dirs.values()))} tasks")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
