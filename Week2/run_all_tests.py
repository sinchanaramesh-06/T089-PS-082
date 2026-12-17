"""Run the repository's complete currently included pytest suite.

Run from any working directory with:
    python /path/to/repository/run_all_tests.py

The test modules are maintained in the repository's tests/ directory.
"""

from pathlib import Path
import sys


def main() -> int:
    try:
        import pytest
    except ImportError:
        print("pytest is required. Install project dependencies with: python -m pip install -r requirements.txt")
        return 2

    project_root = Path(__file__).resolve().parent
    tests_dir = project_root / "tests"
    if not tests_dir.is_dir():
        print(f"Test directory not found: {tests_dir}")
        return 2

    # Make the package importable even when this script is launched elsewhere.
    src_dir = project_root / "src"
    sys.path.insert(0, str(src_dir))

    print(f"Running tests from: {tests_dir}", flush=True)
    return int(pytest.main(["-v", str(tests_dir)]))


if __name__ == "__main__":
    raise SystemExit(main())
