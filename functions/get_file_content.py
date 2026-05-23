import os
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        working_dir_abs_path = os.path.abspath(working_directory)
        target_file_abs_path = os.path.normpath(
            os.path.join(working_dir_abs_path, file_path)
        )

        valid_target_file_path = (
            os.path.commonpath([working_dir_abs_path, target_file_abs_path])
            == working_dir_abs_path
        )
        if not valid_target_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_abs_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            # check if the file is larger than the limit by accessig one more character
            if f.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

        return file_content_string

    except Exception as e:
        return f"Error getting file contents: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file within the working directory",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list its contents, relative to the working directory",
            ),
        },
    ),
)
