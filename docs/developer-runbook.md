# NeetCode Submissions – Developer Runbook

## Prerequisites
- Python 3.9+ installed on your machine (verify with `python3 --version`).
- Git installed for cloning the repository.

## Local Setup & Development
1. 1. Clone the repository:
2.    ```bash
3.    git clone https://github.com/SudeshDahale/neetcode-submissions.git
4.    cd neetcode-submissions
5.    ```
6. 
7. 2. (Optional but recommended) Create an isolated Python environment:
8.    ```bash
9.    python3 -m venv .venv
10.    source .venv/bin/activate   # On Windows: .venv\Scripts\activate
11.    ```
12. 
13. 3. Install any third‑party dependencies (the project currently has no external packages, but a `requirements.txt` placeholder is present for future use):
14.    ```bash
15.    pip install -r requirements.txt   # If the file is empty, this step will complete quickly.
16.    ```
17. 
18. 4. Verify the repository structure:
19.    ```bash
20.    tree "Data Structures & Algorithms" -L 2
21.    ```
22.    You should see directories such as `duplicate-integer/` and `is-anagram/` each containing a `submission-0.py` file.

## Running Tests
```bash
```bash
# Run the duplicate‑integer solution
python "Data Structures & Algorithms/duplicate-integer/submission-0.py" < input.txt

# Run the anagram solution
python "Data Structures & Algorithms/is-anagram/submission-0.py" < input.txt
```
```

## Troubleshooting
### `python: command not found` or `python3: command not found`
**Resolution:** Install Python 3.9+ and ensure it is added to your system PATH. On macOS use Homebrew (`brew install python@3.11`). On Ubuntu use `sudo apt-get install python3`. Verify with `python3 --version`.

### `ModuleNotFoundError` when running a script
**Resolution:** Activate the virtual environment created in step 2 (`source .venv/bin/activate`). If the script imports modules that are not part of the standard library, add them to `requirements.txt` and run `pip install -r requirements.txt`.

### Permission denied when executing a script
**Resolution:** Ensure you have read permission for the file and that you are invoking it with the Python interpreter, not as an executable. Use `python "path/to/script.py"`.

### Unexpected output or runtime errors
**Resolution:** Check that the input format you provide matches the expectations of the solution script (most scripts read from `stdin`). Create a small `input.txt` file that follows the problem statement and pipe it as shown in the testing commands.


