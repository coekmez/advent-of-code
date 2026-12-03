import os
from datetime import datetime


def get_input_path(filename: str, dataset_folder_name: str = "dataset"):
    filename_no_ext, ext = os.path.splitext(filename)
    year_dir = os.path.dirname(filename)
    inputname = os.path.basename(filename_no_ext) + ".txt"

    return os.path.join(year_dir, dataset_folder_name, inputname)


def timeit(func):
    t_0 = datetime.now().microsecond

    def inner(x):
        return func(x)

    print(f"Execution time: {(datetime.now().microsecond - t_0)} ms")

    return inner
