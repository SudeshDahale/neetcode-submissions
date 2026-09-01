# Developer Runbook: neetcode-submissions

## Prerequisites
- Git
- Python 3.8 or newer (the scripts are written for Python 3)
- Optional: virtualenv or Python's built‑in venv module for isolated environments

## Local Setup & Development
1. 1. **Clone the repository**
2.    ```bash
3.    git clone https://github.com/SudeshDahale/neetcode-submissions.git
4.    cd neetcode-submissions
5.    ```
6. 
7. 2. **Create an isolated Python environment** (recommended)
8.    ```bash
9.    python3 -m venv .venv
10.    source .venv/bin/activate   # on macOS/Linux
11.    .\\venv\\Scripts\\activate # on Windows
12.    ```
13. 
14. 3. **Install dependencies** (the repository does not ship a `requirements.txt`, so the only requirement is the standard library). If you add third‑party packages later, list them here and run:
15.    ```bash
16.    pip install -r requirements.txt
17.    ```
18. 
19. 4. **Verify the Python interpreter**
20.    ```bash
21.    python --version   # should report 3.8+
22.    ```

## Running Tests
```bash
Run any solution script directly with the Python interpreter. Example:
```bash
python "Data Structures & Algorithms/duplicate-integer/submission-0.py"
python "Data Structures & Algorithms/is-anagram/submission-0.py"
```
If you add a test suite later (e.g., using `unittest` or `pytest`), invoke it with the usual command (`python -m unittest discover` or `pytest`).
```

## Troubleshooting
### `SyntaxError` or `IndentationError` when executing a script
**Resolution:** Make sure you are using Python 3.x. The repository is written for Python 3; running it with Python 2 will raise syntax errors.

### `ModuleNotFoundError` for a third‑party package
**Resolution:** Install the missing package into your active virtual environment, e.g., `pip install package-name`. If the repository adds a `requirements.txt` in the future, run `pip install -r requirements.txt`.

### File not found: `Data Structures & Algorithms/...`
**Resolution:** Paths contain spaces. Either quote the whole path (as shown in the testing commands) or escape the spaces (`Data\ Structures\ &\ Algorithms/...`). Ensure you are running the command from the repository root.

### Virtual environment activation fails
**Resolution:** Confirm you are using the correct activation script for your OS (`source .venv/bin/activate` on macOS/Linux, `.\\venv\\Scripts\\activate` on Windows). If the `.venv` directory does not exist, recreate it with `python3 -m venv .venv`.


