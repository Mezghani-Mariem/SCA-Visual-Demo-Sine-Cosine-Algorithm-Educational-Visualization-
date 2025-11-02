"""
SCA Visual Demo – Sine Cosine Algorithm (Educational Visualization)
Author: Mariem Mezghani
Date: 2025-11-02
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import time

# -------------------------------
# Benchmark Functions
# -------------------------------
def sphere(x):
    return np.sum(x ** 2)

def rastrigin(x):
    return 10 * len(x) + np.sum(x ** 2 - 10 * np.cos(2 * np.pi * x))

def rosenbrock(x):
    return np.sum(100 * (x[1:] - x[:-1] ** 2) ** 2 + (x[:-1] - 1) ** 2)

# Map names to functions for easy switching
benchmarks = {
    "Sphere": sphere,
    "Rastrigin": rastrigin,
    "Rosenbrock": rosenbrock
}

# -------------------------------
# SCA Implementation
# -------------------------------
def SCA(obj_func, dim=10, lb=-100, ub=100, num_agents=30, max_iter=200):
    X = np.random.uniform(lb, ub, (num_agents, dim))
    best_pos = np.zeros(dim)
    best_score = float("inf")
    convergence_curve = []
    trajectory = []

    start = time.time()
    for t in range(max_iter):
        r1 = 2 - t * (2 / max_iter)
        for i in range(num_agents):
            fitness = obj_func(X[i])
            if fitness < best_score:
                best_score = fitness
                best_pos = X[i].copy()

        for i in range(num_agents):
            for j in range(dim):
                r2, r3, r4 = np.random.rand(), np.random.rand(), np.random.rand()
                if r4 < 0.5:
                    X[i, j] = X[i, j] + r1 * np.sin(r2) * abs(r3 * best_pos[j] - X[i, j])
                else:
                    X[i, j] = X[i, j] + r1 * np.cos(r2) * abs(r3 * best_pos[j] - X[i, j])
                X[i, j] = np.clip(X[i, j], lb, ub)
        convergence_curve.append(best_score)
        trajectory.append(best_pos.copy())
    
    elapsed = time.time() - start
    return best_score, best_pos, np.array(convergence_curve), np.array(trajectory), elapsed

# -------------------------------
# Visualization Helpers
# -------------------------------
def plot_surface(func, title, lb=-5, ub=5):
    X = np.linspace(lb, ub, 200)
    Y = np.linspace(lb, ub, 200)
    X, Y = np.meshgrid(X, Y)
    Z = np.zeros_like(X)
    for i in range(X.shape[0]):
        for j in range(X.shape[1]):
            Z[i, j] = func(np.array([X[i, j], Y[i, j]]))

    fig = plt.figure(figsize=(7, 5))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(X, Y, Z, cmap="viridis", alpha=0.8)
    ax.set_title(f"{title} Function Landscape")
    ax.set_xlabel("X₁")
    ax.set_ylabel("X₂")
    ax.set_zlabel("f(X)")
    plt.show()

def plot_convergence(curves, labels):
    plt.figure(figsize=(8, 5))
    for curve, label in zip(curves, labels):
        plt.plot(curve, label=label)
    plt.title("Convergence Curves Comparison")
    plt.xlabel("Iteration")
    plt.ylabel("Best Fitness")
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_trajectory(trajectory, func, lb=-5, ub=5):
    X = np.linspace(lb, ub, 200)
    Y = np.linspace(lb, ub, 200)
    X, Y = np.meshgrid(X, Y)
    Z = np.zeros_like(X)
    for i in range(X.shape[0]):
        for j in range(X.shape[1]):
            Z[i, j] = func(np.array([X[i, j], Y[i, j]]))

    plt.figure(figsize=(6, 5))
    plt.contourf(X, Y, Z, levels=50, cmap="viridis")
    plt.plot(trajectory[:, 0], trajectory[:, 1], "r.-", label="Best Path")
    plt.title("SCA Search Trajectory (2D View)")
    plt.xlabel("X₁")
    plt.ylabel("X₂")
    plt.legend()
    plt.show()

# -------------------------------
# Run Demo
# -------------------------------
if __name__ == "__main__":
    print("🔹 SCA Deep Visualization Demo")

    # Step 1: Show landscapes
    for name, func in benchmarks.items():
        plot_surface(func, name, lb=-5, ub=5)

    # Step 2: Run SCA for each benchmark
    results, curves, names = [], [], []
    for name, func in benchmarks.items():
        print(f"\nRunning on {name} function...")
        best_score, best_pos, curve, traj, time_ = SCA(func, dim=2, lb=-5, ub=5, max_iter=100)
        results.append((name, best_score, time_))
        curves.append(curve)
        names.append(name)
        print(f"✅ {name}: Best fitness = {best_score:.6f} | Time = {time_:.2f}s")
        plot_trajectory(traj, func)

    # Step 3: Compare convergence
    plot_convergence(curves, names)

    # Step 4: Summary table
    print("\n📊 Summary Results:")
    print(f"{'Function':<12} | {'Best Fitness':<15} | {'Runtime (s)':<10}")
    print("-" * 45)
    for name, best, t in results:
        print(f"{name:<12} | {best:<15.6e} | {t:<10.2f}")