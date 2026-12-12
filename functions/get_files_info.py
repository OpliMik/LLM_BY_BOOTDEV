import os
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "List files and directories in a project folder.",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Relative directory path. Use '.' for the project root.",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.realpath(working_directory)
        target_dir = os.path.realpath(os.path.join(working_dir_abs, directory))


        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return (
                f'Error: Cannot list "{directory}" as it is outside '
                "the permitted working directory"
            )

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        lines = []
        with os.scandir(target_dir) as entries:
            for entry in entries:
                size = entry.stat(follow_symlinks=False).st_size
                is_dir = entry.is_dir(follow_symlinks=False)
                lines.append(
                    f"- {entry.name}: file_size={size} bytes, is_dir={is_dir}"
                )

        return "\n".join(lines)


    except (OSError, ValueError) as error:
        return f"Error: {error}"
