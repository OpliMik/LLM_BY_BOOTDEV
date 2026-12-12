import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir = os.path.realpath(working_directory)
        target_file = os.path.realpath(os.path.join(working_dir, file_path))

        if os.path.commonpath([working_dir, target_file]) != working_dir:
            return (
                f'Error: Cannot write to "{file_path}" as it is outside '
                "the permitted working directory"
            )

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        with open(target_file, "w", encoding="utf-8") as file:
            written = file.write(content)

        return f'Successfully wrote to "{file_path}" ({written} characters written)'
    except (OSError, ValueError) as error:
        return f"Error: {error}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write text to a project file, replacing its contents if it exists.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file to write.",
                },
                "content": {
                    "type": "string",
                    "description": "Exact text to write.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
