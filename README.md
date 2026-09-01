# NeetCode Submissions

A curated collection of Python solutions for common coding interview problems.

## Overview

This repository hosts a monolithic collection of Python scripts, each implementing a solution to a specific problem from the NeetCode curriculum. The solutions are organized by topic under the `Data Structures & Algorithms` directory, making it easy to navigate and study individual algorithms and data‑structure techniques.

## Features

- Hundreds of problem‑specific Python files, each named `submission-0.py` for reproducibility.
- Logical directory hierarchy grouping problems by theme (e.g., `duplicate-integer`, `is-anagram`).
- Self‑contained scripts with no external dependencies beyond the Python standard library.
- Clear, commented implementations that can be executed directly to test correctness.

## Quick Start

```bash
git clone https://github.com/SudeshDahale/neetcode-submissions.git
cd neetcode-submissions
# Ensure you have Python 3.8+ installed
python3 -m venv venv
source venv/bin/activate  # on Windows use `venv\Scripts\activate`
# No additional packages are required; run any solution directly, e.g.:
python "Data Structures & Algorithms/is-anagram/submission-0.py"
```

## Architecture

All code lives in a single Python monolith: each problem is an independent script, and there is no shared framework or service layer. The repository’s structure is purely hierarchical on the filesystem, with each topic folder containing its solution script.

---
*This file is kept in sync by [AutoScribe](https://github.com) — edits here may be overwritten on the next sync.*
