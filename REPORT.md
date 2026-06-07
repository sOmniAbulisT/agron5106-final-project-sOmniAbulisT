# Comprehensive Project Report: Movie Selection to Cure Choise Paralysis

## 1. Project Overview & Objective
This project addresses the problem of **choice paralysis** and optimal scheduling for a weekend movie marathon. The system aims to select a subset of movies from the TMDb (The Movie Database) dataset that maximizes the total collective user rating (popularity/quality) while strictly adhering to a hard constraint of a **900-minute (15-hour) total runtime limit**. 

To explore and solve this highly combinatorial discrete search space, two distinct metaheuristic frameworks were designed and implemented from scratch in Python:
1. **Genetic Algorithm (GA):** A population-based evolutionary strategy leveraging tournament selection, uniform crossover, and dimension-dependent mutation.
2. **Simulated Annealing (SA):** A local search trajectory-based optimization technique utilizing a stochastic cooling schedule, Metropolis acceptance criteria, and thermal equilibrium iterations.

---

## 2. Repository File Structure
The project adheres to a highly modular, decoupled software engineering architecture, isolating data mutation, mathematical evaluation, core optimization heuristics, and validation testing:

```
agron5106-final-project-sOmniAbulisT/
│
├── .github/workflows/       # Continuous Integration / Automated testing workflows
├── data/
│   ├── raw/                 # Source file directory
│   │   └── tmdb_5000_movies.csv
│   └── processed/           # High-performance binary serialized data
│       ├── titles.npy
│       ├── runtimes.npy
│       └── ratings.npy
│
├── src/                     # Source Code Core Modules
│   ├── __init__.py
│   ├── preprocess.py        # Data pipeline, filtering, and serialization
│   ├── objective.py         # Cost evaluation and penalty constraint handling
│   ├── GA.py                # Genetic Algorithm implementation
│   └── SA.py                # Simulated Annealing implementation
│
├── test/                    # Robust Pytest Unit Testing Suite
│   ├── test_preprocess.py
│   ├── test_objective.py
│   ├── test_GA.py
│   └── test_SA.py
│
├── main.py                  # Primary execution workflow pipeline
├── requirements.txt         # Managed project dependencies
├── README.md                # General public portfolio documentation
└── REPORT.md                # Comprehensive technical grading report (this file)
```

## 3. Environment Setup & Dependencies
The project relies strictly on stable open-source libraries focused on numerical scientific computing and automated unit testing:

* Python Version: Python 3.12+

* Core Dependencies:

  * numpy: Utilized exclusively for fast vectorized array masking, multidimensional array allocations, and binary serialization.

  * pandas: Utilized solely within the offline data preprocessing pipeline for structured CSV parsing and conditional column filtering.

  * pytest: Installed to discover and execute granular validation assertions across core operators.

**Installation & Virtual Environment Activation**

```
# Clone the repository
git clone [https://github.com/agron5106-2026/agron5106-final-project-sOmniAbulisT.git](https://github.com/agron5106-2026/agron5106-final-project-sOmniAbulisT.git)
cd agron5106-final-project-sOmniAbulisT

# Instantiate isolated python environment
python -m venv .venv

# Activate environment
# On Windows (Command Prompt):
source venv\Scripts\activate

# Install exact requirements
pip install -r requirements.txt
```

## 4. Step-by-Step Instructions to Reproduce
To ensure absolute reproducibility, the complete pipeline can be re-run from scratch using the following linear sequence:

Step 1: Execute Data Preprocessing

Parses the raw CSV data, filters out noise/outliers, and outputs highly efficient binary NumPy matrices into the target directory.

```
python src/preprocess.py
```

Step 2: Execute Main Benchmarking Code

Loads the preprocessed binary matrices, sets algorithm configurations, runs both GA and SA sequentially, and outputs structural runtime diagnostics, optimization trends, and the final curated top-3 movie recommendations.

```
python main.py
```

## 5. Technical Design Decisions & Justifications

### 5.1 Data Pipeline and Filtering Thresholds (`src/preprocess.py`)

* Decision: Implemented strict subset selection filtering rules: `runtime > 0`, `vote_average > 0`, and a robust reputation threshold of `vote_count >= 500`.

* Justification: Raw datasets contain structural artifacts like unreleased titles or missing data records. Restricting `vote_count` to $\ge 500$ prevents the algorithms from picking obscure, highly volatile entries (e.g., a movie with a single 10.0 rating vote), ensuring recommendations carry verified public consensus.

* Decision: Vectorized serialization via `np.save()` into `.npy` binary files.

* Justification: Standard CSV text loading via Pandas introduces substantial execution latency during iterative algorithmic evaluation. Serialization to native binary files compresses disk space and allows instantaneous data loading directly into memory arrays, eliminating parsing overhead completely.

### 5.2 Objective Function and Penalty Formulation (`src/objective.py`)

* Decision: Constructed a hard penalty mapping that immediately assigns a cost of `999999.0` if `total_runtime > 900` or if zero movies are selected.

* Justification: Metaheuristics perform most efficiently across continuous or unbounded search surfaces. Instead of discarding unfeasible chromosome configurations or states which disrupts geometric trajectories, a heavy step penalty safely guides both GA and SA away from illegal terrain while leaving near-boundary exploration active.

* Decision: Transformed the rating maximization goal into a minimization pattern by returning `float(-total_rating)`.

* Justification: Standard scientific optimization routines are structurally uniform minimizing processes. Inverting the sign bridges the mathematical formulation seamlessly with the underlying minimization architecture of both `np.argmin` (GA) and cost differentials (SA).

### 5.3 Genetic Algorithm (`src/GA.py`)

* Decision: Populations are initialized explicitly with only 2 to 4 randomly selected active movies per chromosome string (`population = np.zeros`).

* Justification: If standard uniform random binary initialization (50% density) were deployed on a high-dimensional chromosome, virtually 100% of the initial population would violate the 900-minute threshold. The entire population would report a flat penalty of `999999.0`, causing absolute loss of selection pressure (zero gradient). Starting sparsely guarantees initial feasible strings, allowing the algorithm to organically grow toward the boundary.

* Decision: Implemented bitwise uniform crossover guided by a random boolean matrix mask `np.random.rand(gene_length) < 0.5` instead of single-point or two-point slicing.

* Justification: Movies are fundamentally independent entities in a selection bag; their spatial proximity in the dataset row indexing carries zero physical schema correlation. Slicing crossovers would artificially bind adjacent rows together. Uniform crossover treats each movie trait independently, accelerating combinations of good individual titles.

* Decision (Dynamic Dimensional Mutation Rate): Configured the mutation rate dynamically as $1 / \text{DIM}$ (where $\text{DIM}$ is the total available movie count).

* Justification: A classic fixed mutation rate (e.g., 1%) across highly dimensional strings means several dozen bits mutate simultaneously every generation. This completely shatters fine-tuned historical evolutionary structures (disruptive mutation). Setting the rate to $1/\text{DIM}$ ensures that mathematically, exactly one single movie selection state is flipped per mutation event, stabilizing convergence

### 5.4 Simulated Annealing (`src/SA.py`)

* Decision: Incorporated an inner loop running for `nIter = 100` steps before reducing the global system temperature.

* Justification: Decreasing the system temperature too rapidly restricts the algorithm's ability to reach local thermal stability. Keeping the temperature constant for fixed operational intervals allows the local search to thoroughly map out neighboring solution topographies before structural freezing sets in.

* Decision: Encapsulated the classic Metropolis evaluation inside a `try-except OverflowError` block.

* Justification: In late-stage execution intervals where temperature approaches its lower bound (`stop_temp = 0.01`), computing $\exp(-\Delta E / T)$ when encountering a substantial positive cost regression can generate an exponential divisor that overflows standard numeric floats. Catching this error and forcing `acceptance_prob = 0` guarantees production-grade continuous execution without script crashes.

## 6. Documentation of AI Tool Usage
All interactions with artificial intelligence models during development have been logged and validated below:

* Scope of Generation: Assisted in drafting structured layouts for documentation markdown templates (`README.md` and `REPORT.md`) and refining formatting syntax for code commentaries. Since the project showcase and portfolio require professional English communication, AI assistance was leveraged to overcome language barriers and ensure the technical documentation is grammatically correct, clearly articulated, and aligned with professional software engineering standards.

* All underlying heuristic logic, matrix design formulations, objective calculations, and code architecture were entirely conceptualized, written, and debugged by the student author. The AI was strictly utilized as a linguistic and structural polishing tool, not as a core logic generator.