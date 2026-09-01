# neetcode-submissions

A curated collection of Python solutions for NeetCode algorithm challenges.

## Overview

This repository houses a comprehensive set of Python implementations for the algorithm problems presented in the NeetCode curriculum. Each problem resides in its own dedicated folder under the `Data Structures & Algorithms` directory, containing a self‑contained `submission-0.py` file that can be executed directly. The project is organized as a single monolithic codebase, making it easy to explore, test, and extend the solutions.

## Features

- One‑folder‑per‑problem layout for clear navigation (e.g., `duplicate-integer`, `is-anagram`).
- Each solution includes a ready‑to‑run `submission-0.py` script with a standard function signature.
- Consistent Python 3.x code style across all solutions, adhering to PEP 8 guidelines.
- Comprehensive README with quick‑start instructions and usage examples.
- No external dependencies – pure Python implementations suitable for offline execution.

## Quick Start

```bash
```bash
# Clone the repository
git clone https://github.com/SudeshDahale/neetcode-submissions.git
cd neetcode-submissions

# (Optional) Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Run a sample solution, e.g., the "is-anagram" problem
python "Data Structures & Algorithms/is-anagram/submission-0.py"
```
```

## Architecture

The project follows a monolithic architecture where all algorithm solutions are stored in a single repository. Each problem is a static module consisting of a solitary Python script; there is no runtime service layer or database. The static‑site aspect refers to the repository’s documentation (README and any markdown files) which are rendered directly by GitHub, providing a simple, navigable view of the codebase.

---
*This file is kept in sync by [AutoScribe](https://github.com) — edits here may be overwritten on the next sync.*
