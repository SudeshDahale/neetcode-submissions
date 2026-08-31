# Developer Runbook for neetcode-submissions

## Prerequisites
- Python 3.9+ installed and added to PATH
- Git for version control
- A code editor or IDE (VS Code, PyCharm, etc.)

## Local Setup & Development
1. 1. Clone the repository:
2.    ```
3.    git clone https://github.com/SudeshDahale/neetcode-submissions.git
4.    cd neetcode-submissions
5.    ```
6. 2. (Optional) Create and activate a virtual environment to isolate dependencies:
7.    ```
8.    python -m venv venv
9.    # Windows
10.    venv\Scripts\activate
11.    # macOS/Linux
12.    source venv/bin/activate
13.    ```
14. 3. Install any required third‑party packages (if a `requirements.txt` is added in the future). At the moment the project consists solely of pure‑Python scripts, so no additional packages are required.
15. 4. Verify the repository structure:
16.    ```
17.    tree .
18.    # Expected output includes:
19.    # Data Structures & Algorithms/duplicate-integer/submission-0.py
20.    # Data Structures & Algorithms/is-anagram/submission-0.py
21.    # README.md
22.    ```

## Running Tests
```bash
There are no automated test suites bundled with this repository. To run a solution locally, execute the corresponding script with Python, e.g.:
```bash
python "Data Structures & Algorithms/duplicate-integer/submission-0.py"
```
If you wish to add ad‑hoc tests, you can create a small driver script that imports the solution functions and asserts expected outputs, then run it with `python driver.py`.
```

## Troubleshooting
### `python` command not found or points to an older Python version.
**Resolution:** Install Python 3.9+ from https://www.python.org/downloads/ and ensure the installation directory is added to your system PATH. Verify with `python --version`.

### Permission denied when trying to execute scripts on Unix‑like systems.
**Resolution:** Make sure the script has read permissions. You can add execute permission with `chmod +x "Data Structures & Algorithms/is-anagram/submission-0.py"` or simply run it with `python <script>`.

### Import errors when creating a driver script that imports a solution module.
**Resolution:** Use relative imports or adjust `sys.path` to include the repository root. Example:
```python
import sys, os
sys.path.append(os.path.abspath(os.path.join(__file__, '..', '..')))
from Data.Structures..Algorithms.is-anagram.submission_0 import <function_name>
```


