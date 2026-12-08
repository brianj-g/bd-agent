import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_absolute = os.path.abspath(working_directory)
        target_dir = os.path.normpath(
            os.path.join(
                working_dir_absolute,
                directory
            )
        )

        is_valid_target_dir = os.path.commonpath([working_dir_absolute, target_dir]) == working_dir_absolute

        if not is_valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f"Error: {e}"
        

