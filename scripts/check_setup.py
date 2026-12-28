"""Check that the environment is installed and the project folders exist."""

import matplotlib
import pandas
import sklearn

from flaky_generalisation.paths import PROJECT_ROOT, RAW_DATA_DIR, RESULTS_DIR


def main() -> None:
    for package in (pandas, sklearn, matplotlib):
        print(f"{package.__name__} {package.__version__}")
    for folder in (RAW_DATA_DIR, RESULTS_DIR):
        if not folder.is_dir():
            raise FileNotFoundError(f"Missing project folder: {folder}")
        print(f"found {folder.relative_to(PROJECT_ROOT).as_posix()}")
    print("Setup OK")


if __name__ == "__main__":
    main()
