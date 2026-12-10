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
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        entries: list[str] = []
        for entry in os.listdir(target_dir):
            file_path = os.path.join(target_dir, entry)
            entries.append(f"- {entry}: file_size={os.path.getsize(file_path)}, is_dir={os.path.isdir(file_path)}")
        
        return "\n".join(entries) 
    except Exception as e:
        return f"Error: {e}"
        

