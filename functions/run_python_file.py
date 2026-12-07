import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args:list[str] | None = None) -> str:
    try:
        working_path_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path_abs, file_path))
        valid_target_path = os.path.commonpath([working_path_abs, target_path]) == working_path_abs
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_path]
        if args != None:
            command.extend(args)

        output = subprocess.run(
            command,
            cwd=working_path_abs,
            capture_output= True,
            text=True,
            timeout=30,
            )
        result_text = ""
        if output.returncode != 0:
            result_text += f'Process exited with code {output.returncode}\n'
        if output.stdout == "" and output.stderr == "":
            result_text += f'No output produced\n'
        if output.stdout != "":
            result_text += f'STDOUT:{output.stdout}\n'
        if output.stderr != "":
            result_text += f'STDERR:{output.stderr}\n'
        return result_text

    except Exception as error:
        return f'Error: {error}'

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python file in the working directory, given that it is a valid python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to run the python script from, relative to the working directory (default is the working directory itself)"
                },
                "args": {
                    "type": "array[strings]",
                    "description": "A list of arguments passed to the python file in th form of a list of strings"
                }
            }
        }
    }
}