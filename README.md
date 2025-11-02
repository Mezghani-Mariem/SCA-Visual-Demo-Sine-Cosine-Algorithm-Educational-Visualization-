## 📘 Overview

The **Sine Cosine Algorithm (SCA)** is a **nature-inspired metaheuristic optimization algorithm** proposed by *Seyedali Mirjalili (2016)*.  
It is based on the mathematical properties of **sine** and **cosine** functions to move a population of candidate solutions toward the global optimum.

SCA belongs to the family of **population-based global optimization algorithms**, similar to PSO, GWO, and GA.  
It is simple, derivative-free, and powerful for solving both mathematical and real-world optimization problems.

---

## 🎯 Problem Statement

Optimization problems aim to find the **best possible solution** to minimize or maximize a given objective function:

\[
\min f(x_1, x_2, ..., x_n)
\]

In simple math problems, we can find the minimum by setting the derivative to 0.  
However, in **real-world applications** (AI, engineering, ML tuning, etc.), the objective function is often:
- Nonlinear  
- Non-differentiable  
- Noisy or black-box  
Hence, derivative-based methods fail — and algorithms like **SCA** are used.

---

## 🧠 Algorithm Intuition

Imagine several **explorers** scattered randomly on a landscape representing your function.  
Each explorer measures how "high or low" they are (fitness value).  
They then:
1. **Compare** who is in the best (lowest) position.  
2. **Move** around that best position using sine and cosine waves.  
3. **Repeat** until all converge near the global minimum.

The mathematical model:

\[
X_i^{t+1} =
\begin{cases}
X_i^t + r_1 \times \sin(r_2) \times |r_3 P_{best} - X_i^t| & \text{if } r_4 < 0.5 \\
X_i^t + r_1 \times \cos(r_2) \times |r_3 P_{best} - X_i^t| & \text{otherwise}
\end{cases}
\]

Where:
- \(r_1\) controls exploration ↔ exploitation balance  
- \(r_2, r_3, r_4\) are random numbers in [0,1]  
- \(P_{best}\) is the current best position found  
- \(X_i\) is the position of the *i-th* agent  

---

## 🧩 Key Features

- ✅ Derivative-free optimization  
- ✅ Works with any objective function (mathematical or real-world)  
- ✅ Balances global and local search using sine/cosine dynamics  
- ✅ Simple to implement and extend  
- ✅ Scalable for multi-dimensional problems  

---

## 🧮 Benchmark Functions

The algorithm was tested on 3 well-known benchmark functions:

| Function | Formula | Global Minimum |
|-----------|----------|----------------|
| **Sphere** | \( f(x) = \sum x_i^2 \) | \( f(0) = 0 \) |
| **Rastrigin** | \( f(x) = 10n + \sum (x_i^2 - 10\cos(2\pi x_i)) \) | \( f(0) = 0 \) |
| **Rosenbrock** | \( f(x) = \sum [100(x_{i+1} - x_i^2)^2 + (x_i - 1)^2] \) | \( f(1,1,...,1) = 0 \) |
