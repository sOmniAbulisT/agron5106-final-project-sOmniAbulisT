# TMDB Movie Recommendation System via Metaheuristics (GA & SA)

This repository contains the final project for **AGRON 5106 (Computational Skills for Biological Data Analysis)**. The core objective of this project is to model a "Weekend Movie Marathon Recommendation System" as a classic **0-1 Knapsack Problem**. 

We have implemented two object-oriented, fully decoupled metaheuristic engines: a **Genetic Algorithm (GA)** (population-based) and **Simulated Annealing (SA)** (trajectory-based). Under a strict weekend time constraint of 15 hours (900 minutes), the system efficiently searches through 1,612 real-world TMDB movies to maximize the total accumulated IMDb rating.

This project strictly adheres to modern software engineering best practices, including **Issue-Driven Development (IDD)**, **Feature Branching**, **Test-Driven Development (TDD Practice)**, and automated Continuous Integration (CI) via **GitHub Actions**.

---

## Project Directory Structure

```text
.
├── data/
│   └── processed/          # Generated serialized feature matrices (*.npy)
├── src/
│   ├── GA.py               # Pure, decoupled Genetic Algorithm engine
│   ├── SA.py               # Pure, decoupled Simulated Annealing engine
│   ├── objective.py        # Objective function with crash prevention & hard penalties
│   └── preprocess.py       # TMDB raw data cleaning, transformation & feature extraction
├── test/
│   ├── test_GA.py          # Unit tests for GA operators (Selection, Crossover, Mutation)
│   ├── test_objective.py   # Unit tests for the objective function & boundary penalties
│   └── test_preprocess.py  # Unit tests for preprocessing data types & dimensions
├── main.py                 # Project orchestrator (Unified entry point for benchmarking)
├── pytest.ini              # Pytest configuration file
├── requirements.txt        # Project dependency list
└── README.md               # Project documentation (This file)
