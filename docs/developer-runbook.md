# Developer Runbook for SudeshDahale/neetcode-submissions

## Prerequisites
- Operating System: Any (Linux, macOS, Windows).
- Python 3.8+ installed and added to PATH.
- Git for version control.

## Local Setup & Development
1. 1. Clone the repository:
2.    ```
3.    git clone https://github.com/SudeshDahale/neetcode-submissions.git
4.    cd neetcode-submissions
5.    ```
6. 2. (Optional) Create and activate a virtual environment to isolate dependencies:
7.    ```
8.    python -m venv .venv
9.    # On macOS/Linux
10.    source .venv/bin/activate
11.    # On Windows
12.    .venv\Scripts\activate
13.    ```
14. 3. Install any third‑party libraries required by the solutions. Most scripts are pure‑Python, but if a script imports a package (e.g., `numpy`, `networkx`), install it:
15.    ```
16.    pip install -r requirements.txt   # (file may be empty or missing; safe to run)
17.    ```
18.    *If `requirements.txt` does not exist, inspect the script for import statements and install the missing packages manually.*
19. 4. Verify the Python interpreter version:
20.    ```
21.    python --version   # Should report 3.8 or higher
22.    ```

## Running Tests
```bash
Run any solution script directly with Python. Example commands for the sample submissions:
```bash
# Duplicate Integer problem
python "Data Structures & Algorithms/duplicate-integer/submission-0.py"

# Is Anagram problem
python "Data Structures & Algorithms/is-anagram/submission-0.py"
```
If a script expects input from STDIN, you can provide it via a heredoc or pipe:
```bash
python "Data Structures & Algorithms/is-anagram/submission-0.py" << EOF
listen
silent
EOF
```
```

## Troubleshooting
### `python: command not found` or `python3: command not found`
**Resolution:** Install Python 3.8+ and ensure the executable is on your PATH. On Ubuntu: `sudo apt-get install python3`. On macOS with Homebrew: `brew install python`. On Windows, download the installer from python.org and check "Add Python to PATH" during install.

### ImportError for a third‑party library (e.g., `ModuleNotFoundError: No module named 'numpy'`)
**Resolution:** Activate your virtual environment (if using) and install the missing package: `pip install numpy`. If the repository does not ship a `requirements.txt`, add the package to it for future reproducibility.

### SyntaxError indicating an older Python version (e.g., `SyntaxError: invalid syntax` on f‑strings)
**Resolution:** Ensure you are running Python 3.6+ (f‑strings require 3.6). Check with `python --version`. Use `python3` if the system default `python` points to Python 2.

### FileNotFoundError when running a script with a relative path
**Resolution:** Run the script from the repository root (the directory containing the `Data Structures & Algorithms` folder) or provide the correct relative path. Example: `python "Data Structures & Algorithms/is-anagram/submission-0.py"`.

### Script hangs or waits for input indefinitely
**Resolution:** Many solutions read from `stdin`. Provide the required input via a heredoc, pipe, or by typing directly into the terminal followed by `Enter`. Press `Ctrl+D` (Linux/macOS) or `Ctrl+Z` then `Enter` (Windows) to signal end‑of‑file.


