import json
import os
from pathlib import Path

BASE_COMMIT = "fd183b2ced1cb5857784fe7fb22f4982f671f098cd C:\Users\KIIT\click-factory\task_factorycd C:\Users\KIIT\click-factory\task_factory"
REPO_URL = "https://github.com/pallets/click.git"

def main():
    assert len(BASE_COMMIT) == 40, "BASE_COMMIT must be the full 40-character git SHA!"
    tasks = json.loads(Path("tasks.json").read_text(encoding="utf-8"))
    out_root = Path("generated_tasks")
    out_root.mkdir(exist_ok=True)

    for task in tasks:
        tdir = out_root / task["id"]
        (tdir / "solution").mkdir(parents=True, exist_ok=True)
        (tdir / "tests").mkdir(parents=True, exist_ok=True)
        (tdir / "environment").mkdir(parents=True, exist_ok=True)

        # 1. instruction.md (only file visible to the evaluated AI coding agent)
        (tdir / "instruction.md").write_text(
            f"# {task['title']}\n\n"
            f"## Requirement\n{task['behavior']}\n\n"
            "## Constraints\n"
            "- Implement the new feature cleanly without breaking existing Click behavior.\n"
            "- Do not rely on external network access or credentials.\n",
            encoding="utf-8",
        )

        # 2. task.toml (metadata & 40-char base_commit)
        (tdir / "task.toml").write_text(
            f'id = "{task["id"]}"\n'
            f'title = "{task["title"]}"\n'
            f'repository = "{REPO_URL}"\n'
            f'base_commit = "{BASE_COMMIT}"\n'
            'license = "BSD-3-Clause"\n',
            encoding="utf-8",
        )

        # 3. environment/Dockerfile (builds click at base_commit with pytest)
        (tdir / "environment" / "Dockerfile").write_text(
            "FROM python:3.12-slim\n"
            "RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*\n"
            "WORKDIR /workspace\n"
            f"RUN git clone {REPO_URL} repo && cd repo && git checkout {BASE_COMMIT}\n"
            "WORKDIR /workspace/repo\n"
            "RUN pip install --no-cache-dir -e . pytest\n",
            encoding="utf-8",
        )

        # 4. solution/fix.patch (placeholder until you generate real git diff per task)
        (tdir / "solution" / "fix.patch").write_text("", encoding="utf-8")

        # 5. tests/ files (feature test + SWE-bench-style JSON manifests)
        test_file = f"tests/test_{task['id']}.py"
        (tdir / "tests" / f"test_{task['id']}.py").write_text(
            "import click\n\n"
            f"def test_{task['id']}_feature():\n"
            "    # Replace with real assertion that fails before patch and passes after patch\n"
            "    assert False, 'Feature not implemented yet'\n",
            encoding="utf-8",
        )
        (tdir / "tests" / "fail_to_pass.json").write_text(
            json.dumps([f"{test_file}::test_{task['id']}_feature"], indent=2),
            encoding="utf-8",
        )
        (tdir / "tests" / "pass_to_pass.json").write_text(
            json.dumps(["tests/test_basic.py"], indent=2),
            encoding="utf-8",
        )

    print(f"Generated {len(tasks)} task folders in {out_root.resolve()}")

if __name__ == "__main__":
    main()