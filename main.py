from src.utils import file_utils
import os
import pprint

EXAMPLES_DIR = os.path.join(os.path.dirname(__file__), "examples", "traces")

traces = file_utils.read_trace_files_in_directory(EXAMPLES_DIR)
for trace in traces:
    print("=" * 80)
    print()
    print((trace))
    print()
