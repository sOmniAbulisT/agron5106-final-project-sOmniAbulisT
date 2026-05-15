## Weekly Progress Report (May 9 to May 15)

1. Environment Setup & Reproducibility
To ensure the project is navigable and reproducible for assessment, I established a Python development environment:

* Implemented a Python virtual environment (venv) to isolate project dependencies. This prevents conflicts with system-level packages and ensures consistency.

* Created a requirements.txt file. The environment can be recreated using:

```
pip install -r requirements.txt
```

* Encountered a missing `python3-venv` package in the WSL Ubuntu environment. Resolved this by installing `python3.12-venv` via `apt` and successfully initialized the environment.

2. Data Pipeline & Preprocessing
The core focus of this week was establishing a robust data pipeline for the Netflix dataset (approx. 8,800 entries).

* Source: Utilized the Kaggle Netflix Movies and TV Shows dataset.

* Filtering: Decided to filter for type == 'Movie'.

* Rationale: TV Show durations are measured in "Seasons," which vary in length. For the initial phase of the Netflix Weekend Optimizer, treating movies with a standardized "minutes" unit simplifies the optimization objective.

* Implementation (`src/preprocess.py`):

* Developed a specialized parser using Regular Expressions (`re`) to convert duration strings (e.g., "90 min") into integers.

* The script reads from `data/raw/` and outputs cleaned data to `data/processed/`, maintaining a clear separation between raw and transformed datasets.

3. Technical Quality & Unit Testing
* Testing Framework: Adopted `pytest` for its concise syntax and professional widespread use.

* Test Coverage: Developed `tests/test_preprocess.py` to validate:

  > 1. Successful conversion of standard duration strings to integers.

  > 2. Correct handling of edge cases (e.g., None values or "Season" strings).