import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs_path, directory))

        valid_target_dir = (
            os.path.commonpath([working_dir_abs_path, target_dir])
            == working_dir_abs_path
        )

        if not valid_target_dir:
            return f'  Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'  Error: "{directory}" is not a directory'

        files_info = []
        for content in os.listdir(target_dir):
            current_path = os.path.join(target_dir, content)
            data = f"  - {content}: file_size={os.path.getsize(current_path)}, is_dir={os.path.isdir(current_path)}"
            files_info.append(data)

        return "\n".join(files_info)
    except Exception as e:
        return f"Error: listing files: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
