# Movie selection to cure choice paralysis

![Bash](https://img.shields.io/badge/Shell-WSL2-4EAA25?style=flat-square&logo=gnu-bash&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-GitHub-F05032?style=flat-square&logo=git&logoColor=white)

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
   source venv/bin/activate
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
Total Watch Time: 897.0 mins (Limit: 900 mins)
Total Optimized Value: 69.60 (Summed Rating)
All 10 Selected Movies for Your Weekend Marathon:
  1. The Croods (98.0 mins) | Rating: 6.8
  2. Hotel Transylvania 2 (89.0 mins) | Rating: 6.7
  3. Toy Story (81.0 mins) | Rating: 7.7
  4. The Waterboy (90.0 mins) | Rating: 5.9
  5. Spaceballs (96.0 mins) | Rating: 6.7
  6. The Transporter (92.0 mins) | Rating: 6.6
  7. In Bruges (107.0 mins) | Rating: 7.4
  8. Trainspotting (93.0 mins) | Rating: 7.8
  9. Run Lola Run (81.0 mins) | Rating: 7.2
  10. Bambi (70.0 mins) | Rating: 6.8
============================================================================

========================= 2. START SIMULATED ANNEALING =========================

[SA Results] Total Movies Selected: 9
Total Watch Time: 897.0 mins (Limit: 900 mins)
Total Optimized Value: 59.40 (Summed Rating)
All 9 Selected Movies for Your Weekend Marathon:
  1. Prince of Persia: The Sands of Time (116.0 mins) | Rating: 6.2
  2. WALL·E (98.0 mins) | Rating: 7.8
  3. The Brothers Grimm (118.0 mins) | Rating: 5.6
  4. The Pacifier (95.0 mins) | Rating: 5.8
  5. A Scanner Darkly (100.0 mins) | Rating: 6.8
  6. The Call (94.0 mins) | Rating: 6.6
  7. Machete (105.0 mins) | Rating: 6.3
  8. A Walk to Remember (101.0 mins) | Rating: 7.5
  9. Bambi (70.0 mins) | Rating: 6.8
==============================================================================

```
