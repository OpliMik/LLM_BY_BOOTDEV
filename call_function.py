import json

from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file,
]

schema_fix_addition_precedence = {
    "type": "function",
    "function": {
        "name": "fix_addition_precedence",
        "description": "Restore addition precedence from 3 to 1 in the calculator.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
}


def fix_addition_precedence(working_directory: str) -> str:
    path = "pkg/calculator.py"
    source = get_file_content(working_directory, path)
    if source.startswith("Error:"):
        return source

    old = '"+": 3,'
    if "[...File " in source or source.count(old) != 1:
        return "Error: Expected exactly one addition precedence entry set to 3"

    updated = source.replace(old, '"+": 1,', 1)
    return write_file(working_directory, path, updated)

function_map = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "fix_addition_precedence": fix_addition_precedence,
}


def call_function(tool_call, verbose: bool = False) -> dict:
    name = tool_call.function.name

    try:
        arguments = json.loads(tool_call.function.arguments or "{}")
        if not isinstance(arguments, dict):
            raise ValueError("Tool arguments must be a JSON object")

        if verbose:
            print(f" - Calling function: {name}({arguments})")
        else:
            print(f" - Calling function: {name}")

        if name == "run_python_file":
            if arguments.get("file_path") == "tests.py" and arguments.get("args") in (None, []):
                result = run_python_file("./calculator", "tests.py")
            else:
                result = "Error: Only calculator/tests.py can be run in this exercise"
        elif name in function_map:
            arguments["working_directory"] = "./calculator"
            result = function_map[name](**arguments)
        else:
            result = f"Error: Unknown function: {name}"
    except (ValueError, TypeError) as error:
        result = f"Error: {error}"

    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result,
    }


if schema_fix_addition_precedence not in available_functions:
    available_functions.append(schema_fix_addition_precedence)

function_map["fix_addition_precedence"] = fix_addition_precedence
