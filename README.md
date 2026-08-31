# neetcode-submissions

A curated collection of Python solutions for Data Structures & Algorithms problems from NeetCode.

## Overview

This repository contains standalone Python scripts that solve individual problems from the NeetCode curriculum. Each problem resides in its own subdirectory under `Data Structures & Algorithms/`, with a `submission-0.py` file that implements the solution. The repository is a single‑module monolith, making it easy to explore, run, or benchmark any solution without additional configuration.

## Features

- Over 30 problem solutions covering arrays, strings, linked lists, trees, graphs, and classic algorithmic techniques.
- Each solution is self‑contained in a `submission-0.py` file, requiring only the Python standard library.
- Clear directory structure: `Data Structures & Algorithms/<problem-name>/submission-0.py` for quick navigation.
- Ready‑to‑run scripts – simply execute the Python file to see the solution in action.

## Quick Start

```bash
git clone https://github.com/SudeshDahale/neetcode-submissions.git
cd neetcode-submissions
# No external dependencies – ensure Python 3.9+ is installed
python3 -m pip install --upgrade pip
# Run a sample solution, e.g., duplicate integer problem
python "Data Structures & Algorithms/duplicate-integer/submission-0.py"
```

## Architecture

The project follows a monolithic layout where each algorithmic problem is an independent Python script. All scripts live under a common root directory, `Data Structures & Algorithms/`, and share no runtime dependencies beyond the Python standard library, enabling straightforward execution and testing.

---
*This file is kept in sync by [AutoScribe](https://github.com) — edits here may be overwritten on the next sync.*
