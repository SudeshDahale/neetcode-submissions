# NeetCode Submissions

A collection of Python solutions to NeetCode algorithm challenges.

## Overview

This repository hosts a curated set of Python implementations for algorithm and data‑structure problems from the NeetCode curriculum. Each problem is solved in an isolated `submission-0.py` script, organized under descriptive directories that mirror the problem titles. The repository is a pure Python monolith of static scripts, making it straightforward to explore, run, and extend individual solutions without any external services or complex build steps.

## Features

- One‑to‑one mapping of NeetCode problems to self‑contained Python scripts.
- Clear directory structure: `Data Structures & Algorithms/<problem-name>/submission-0.py`.
- No external dependencies – each script runs with the standard Python library.
- Consistent naming convention (`submission-0.py`) simplifies batch execution or testing.
- Comprehensive set of classic topics: strings, arrays, linked lists, trees, graphs, and more.

## Quick Start

```bash
```bash
# Clone the repository
git clone https://github.com/SudeshDahale/neetcode-submissions.git
cd neetcode-submissions

# (Optional) Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # On Windows use `venv\Scripts\activate`

# Run a specific solution, e.g., the "is-anagram" problem
python "Data Structures & Algorithms/is-anagram/submission-0.py"
```

```

## Architecture

Monolithic collection of static Python scripts. Each problem resides in its own folder under `Data Structures & Algorithms/`, containing a single `submission-0.py` file that can be executed independently. There is no shared application framework, database, or service layer – the repository is a straightforward library of algorithmic examples.

---
*This file is kept in sync by [AutoScribe](https://github.com) — edits here may be overwritten on the next sync.*
