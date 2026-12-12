import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_absolute = os.path.abspath(working_directory)
        file_path_full = os.path.normpath(
            os.path.join(
                working_dir_absolute,
                file_path
            )
        )

        if not os.path.commonpath([working_dir_absolute, file_path_full]) == working_dir_absolute:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(file_path_full):
            f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(file_path_full), exist_ok=True)

        with open(file_path_full, 'w') as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'