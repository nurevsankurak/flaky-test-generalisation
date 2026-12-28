from flaky_generalisation.paths import PROJECT_ROOT, RAW_DATA_DIR, RESULTS_DIR


def test_project_root_contains_pyproject():
    assert (PROJECT_ROOT / "pyproject.toml").is_file()


def test_project_folders_exist():
    assert RAW_DATA_DIR.is_dir()
    assert RESULTS_DIR.is_dir()
