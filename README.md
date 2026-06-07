# Movie selection to cure choice paralysis

## Overview
Ever wondered how to build the perfect weekend movie marathon without exceeding your free time? This project solves exactly that. By treating movie selection as a 0-1 Knapsack optimization problem, this tool implements two metaheuristic algorithms—**Genetic Algorithm (GA)** and **Simulated Annealing (SA)**—to maximize the total movie ratings within a strict 900-minute time constraint using data from the TMDb (The Movie Database) dataset.

## Features
* **Data Pipeline:** Efficient preprocessing of CSV data into NumPy arrays (`.npy`) for high-performance I/O operations.
* **Core Algorithms:** Custom, scratch-built Python implementations of Genetic Algorithm and Simulated Annealing.
* **Automated Testing:** Comprehensive unit tests configured with Pytest to ensure algorithm reliability.
* **Reproducible Workflow:** Designed with clean module separation between data, source code, and tests.

## Repository Structure
* `data/`: Contains raw TMDb dataset and processed `.npy` files (runtimes, ratings, titles).
* `src/`: Core algorithm scripts (`GA.py`, `SA.py`, `objective.py`, `preprocess.py`).
* `test/`: Unit tests for the core modules.
* `main.py`: The primary execution script to run and compare both algorithms.

## Getting Started

### Prerequisites
Ensure you have Python 3.x installed. You will also need the packages listed in `requirements.txt`.
* `numpy`
* `pytest` (for running tests)

### Installation
1. Clone the repository to your local machine:

   ```
   git clone https://github.com/agron5106-2026/agron5106-final-project-sOmniAbulisT.git
   cd agron5106-final-project-sOmniAbulisT
   ```

2. Create and activate a virtual environment:

   ```
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```

3. Install the required dependences:

    ```
    pip install -r requirements.txt
    ```

### Usage 
To generate your optimized movie marathon list, simply run the main script. By default, it will execute both the Genetic Algorithm and Simulated Annealing optimization sequences.

```
python main.py
```

### Expected Output Example:

```
========================= 1. START GENETIC ALGORITHM =========================

[GA Results] Total Movies Selected: 10
Total Watch Time: 882.0 mins (Limit: 900 mins)
Total Optimized Value: 70.90 (Summed Rating)
Top 3 Selected Movies for Your Weekend Marathon:
  - Maleficent (97.0 mins) | Rating: 7.0
  - Kung Fu Panda 2 (91.0 mins) | Rating: 6.7
  - Lilo & Stitch (85.0 mins) | Rating: 7.1
============================================================================

========================= 2. START SIMULATED ANNEALING =========================

[SA Results] Total Movies Selected: 9
Total Watch Time: 863.0 mins (Limit: 900 mins)
Total Optimized Value: 64.40 (Summed Rating)
Top 3 Selected Movies for Your Weekend Marathon:
  - Brave (93.0 mins) | Rating: 6.7
  - Kung Fu Panda (90.0 mins) | Rating: 6.9
  - The Bourne Supremacy (108.0 mins) | Rating: 7.2
==============================================================================

```