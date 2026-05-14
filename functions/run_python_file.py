import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs_path = os.path.abspath(working_directory)
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs_path, file_path))

        if (
            not os.path.commonpath([working_dir_abs_path, file_path_abs])
            == working_dir_abs_path
        ):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", file_path_abs]
        if args:
            command.extend(args)

        completed_process = subprocess.run(
            command,
            cwd=working_dir_abs_path,
            capture_output=True,
            text=True,
            timeout=30,
        )
        return_code = completed_process.returncode
        std_out = completed_process.stdout
        std_err = completed_process.stderr
        if return_code != 0:
            return f"Process exited with code {return_code}"

        if not std_out and not std_err:
            return "No output produced"

        output = ""
        if std_out:
            output += f"STDOUT: {std_out}"
        if std_err:
            output += f"STDERR: {std_err}"

        return output
    except Exception as e:
        return f"Error: executing python file: {e}"
