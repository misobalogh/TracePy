import os

def read_trace_file(file_path: str) -> str:
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError as e:
        raise FileNotFoundError(f"File not found: {file_path}") from e
    except IOError as e:
        raise IOError(f"Error reading file: {file_path}") from e


def read_trace_files_in_directory(directory_path: str) -> list[str]:
    trace_files = []
    try:
        for filename in os.listdir(directory_path):
            if filename.endswith('.txt') or filename.endswith('.log'):
                file_path = os.path.join(directory_path, filename)
                trace_files.append(read_trace_file(file_path))
        return trace_files
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Directory not found: {directory_path}") from e
    except IOError as e:
        raise IOError(f"Error accessing directory: {directory_path}") from e
