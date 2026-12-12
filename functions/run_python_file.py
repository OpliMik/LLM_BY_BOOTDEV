import os
import subprocess
import sys


def run_python_file(
    working_directory: str,
    file_path: str,
    args: list[str] | None = None,
) -> str:
    try:
        working_dir = os.path.realpath(working_directory)
        target_file = os.path.realpath(os.path.join(working_dir, file_path))

        if os.path.commonpath([working_dir, target_file]) != working_dir:
            return (
                f'Error: Cannot execute "{file_path}" as it is outside '
                "the permitted working directory"
            )

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = [sys.executable, target_file]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=working_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout.rstrip()}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr.rstrip()}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")

        return "\n".join(output)
    except Exception as error:
        return f"Error: executing Python file: {error}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a Python file in the project with optional arguments.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the Python file.",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional command-line arguments for the script.",
                },
            },
            "required": ["file_path"],
        },
    },
}
