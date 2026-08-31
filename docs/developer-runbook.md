# Developer Runbook – neetcode-submissions

## Prerequisites
- Git
- Python 3.10 or newer (including pip)
- Operating system with a POSIX-compliant shell (Linux/macOS) or PowerShell (Windows)

## Local Setup & Development
1. 1. Clone the repository:
2.    ```
3.    git clone https://github.com/SudeshDahale/neetcode-submissions.git
4.    cd neetcode-submissions
5.    ```
6. 
7. 2. (Optional but recommended) Create and activate a virtual environment to isolate dependencies:
8.    ```
9.    python -m venv .venv
10.    # On macOS/Linux
11.    source .venv/bin/activate
12.    # On Windows PowerShell
13.    .venv\Scripts\Activate.ps1
14.    ```
15. 
16. 3. Install any third‑party packages if a `requirements.txt` file exists. In this repository there are no external dependencies, so this step can be skipped. If a `requirements.txt` appears in the future, run:
17.    ```
18.    pip install -r requirements.txt
19.    ```
20. 
21. 4. Verify the Python interpreter can locate the source files:
22.    ```
23.    python -c "import sys, pathlib; print('Repo root:', pathlib.Path('.').resolve())"
24.    ```

## Running Tests
```bash
Run an individual solution script directly with Python. Example commands:
```bash
# Duplicate Integer solution
python "Data Structures & Algorithms/duplicate-integer/submission-0.py"

# Is‑Anagram solution
python "Data Structures & Algorithms/is-anagram/submission-0.py"
```
If you add unit tests (e.g., using `pytest`), execute them with:
```bash
pytest
```
```

## Troubleshooting
### `python` command not found or wrong version.
**Resolution:** Install Python 3.10+ from https://www.python.org/downloads/ and ensure the `python` executable points to that version. On Windows you may need to use `py -3` instead of `python`.

### File not found error when running a script (e.g., `No such file or directory: 'Data Structures & Algorithms/duplicate-integer/submission-0.py'`).
**Resolution:** The repository contains spaces in directory names. Enclose the path in quotes (as shown in the testing commands) or escape the spaces. Alternatively, rename the top‑level folder to a path without spaces.

### ImportError or ModuleNotFoundError for custom modules.
**Resolution:** All solution scripts are self‑contained; they do not import other repository modules. If you add shared utilities, ensure the repository root is on `PYTHONPATH` or run the script from the repository root.

### Permission denied when activating the virtual environment on Unix‑like systems.
**Resolution:** Make the activation script executable: `chmod +x .venv/bin/activate` and then source it again.


