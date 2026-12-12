import os

MAX_CHARS = 10_000


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir = os.path.realpath(working_directory)
        target_file = os.path.realpath(os.path.join(working_dir, file_path))

        if os.path.commonpath([working_dir, target_file]) != working_dir:
            return (
                f'Error: Cannot read "{file_path}" as it is outside '
                "the permitted working directory"
            )

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r", encoding="utf-8") as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
    except (OSError, ValueError) as error:
        return f"Error: {error}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read the contents of a text file in the project.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file to read.",
                },
            },
            "required": ["file_path"],
        },
    },
}
