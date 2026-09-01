# NeetCode Submissions Developer Runbook

## Prerequisites
- Git installed (for cloning the repository)
- Python 3.8 or newer installed and added to PATH
- A code editor or IDE (e.g., VS Code, PyCharm) for editing .py files

## Local Setup & Development
1. 1. Clone the repository:
2.    ```
3.    git clone https://github.com/SudeshDahale/neetcode-submissions.git
4.    ```
5. 
6. 2. Change into the project directory:
7.    ```
8.    cd neetcode-submissions
9.    ```
10. 
11. 3. (Optional) Create and activate a virtual environment to isolate dependencies:
12.    ```
13.    python -m venv .venv
14.    # On Windows
15.    .venv\Scripts\activate
16.    # On macOS/Linux
17.    source .venv/bin/activate
18.    ```
19. 
20. 4. Install any third‑party packages required by individual solutions (most files are self‑contained, but if a solution imports an external library, install it with pip, e.g., `pip install <package>`).
21. 
22. 5. Verify the repository structure – algorithm solutions are under the `Data Structures & Algorithms/` directory, each problem in its own sub‑folder (e.g., `Data Structures & Algorithms/duplicate-integer/submission-0.py`).

## Running Tests
```bash
Run a specific solution directly with Python. For example, to test the *duplicate‑integer* problem:
```bash
python "Data Structures & Algorithms/duplicate-integer/submission-0.py" < input.txt
```
Replace `input.txt` with a file containing the problem's input or provide input via stdin.

If you want to execute **all** solution files in one go (useful for sanity checks), you can use a simple shell loop:
```bash
find "Data Structures & Algorithms" -name "submission-*.py" -exec python {} \;
```
This will invoke each `submission-*.py` file sequentially. Any runtime errors will be printed to the console.

Because the repository does not ship an automated test suite, manual execution as shown above is the primary testing method.
```

## Troubleshooting
### `python` command not found or points to an older Python version.
**Resolution:** Install Python 3.8+ from https://python.org and ensure it is added to your system PATH. Verify with `python --version`.

### ImportError for a third‑party library when running a solution.
**Resolution:** Read the top of the solution file to identify the missing package, then install it in your active virtual environment: `pip install <package-name>`.

### FileNotFoundError when trying to run a solution with a relative input file.
**Resolution:** Run the script from the repository root (where the `Data Structures & Algorithms` folder lives) or provide an absolute path to the input file.

### Permission denied on macOS/Linux when executing the `find` loop.
**Resolution:** Ensure the command is run from a directory where you have read permissions. If needed, prepend `sudo` (though it is rarely required for this repo).


