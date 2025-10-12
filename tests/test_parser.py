import os
from utils import file_utils


EXAMPLES_DIR = os.path.join(os.path.dirname(__file__), "..", "examples", "traces")

def test_read_trace_file():
    file = os.listdir(EXAMPLES_DIR)[0]
    trace = file_utils.read_trace_file(os.path.join(EXAMPLES_DIR, file))

    assert trace.startswith("Traceback")
    assert trace is not None
    assert isinstance(trace, str)


def test_list_trace_files():
    traces = file_utils.read_trace_files_in_directory(EXAMPLES_DIR)
    assert len(traces) > 0
    for trace in traces:
        assert trace is not None
        assert isinstance(trace, str)
        assert trace.startswith("Traceback")
