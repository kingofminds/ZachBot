import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if (directory == "."):
            print(f"Results for current directory:")
        else:
            print(f"Result for {directory} directory:")
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        else:
            output = []            
            for item in os.listdir(target_dir):
                item_path = os.path.join(target_dir, item)
                name = item
                item_size = os.path.getsize(item_path)
                is_dir = os.path.isdir(item_path)
                output.append(f"- {name}: file_size={item_size} bytes, is_dir={is_dir}")
            return("\n".join(output))
    except Exception as error:
        return f"Error: {error}"

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)"
                }
            }
        }
    }
}
        