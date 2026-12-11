import os

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_absolute = os.path.abspath(working_directory)
        file_path_full = os.path.normpath(
            os.path.join(
                working_dir_absolute,
                file_path
            )
        )

        is_valid_file_path = os.path.commonpath([working_dir_absolute, file_path_full]) == working_dir_absolute

        if not is_valid_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path_full):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(file_path_full, "r", encoding="utf-8") as f:
            file_content = f.read(10_000)
            if f.read(1):
                file_content += f'[...File "{file_path}" was truncated]'

        return file_content
    except Exception as e:
        return f"Error: {e}"