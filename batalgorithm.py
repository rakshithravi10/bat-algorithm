import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# f(x, y, z) = sin(3x) * sin(3y) * sin(3z) + 0.1*(x² + y² + z²)

def test_function(x):
    # x shape (..., 3)
    s = np.sin(3 * x[..., 0]) * np.sin(3 * x[..., 1]) * np.sin(3 * x[..., 2])
    q = 0.1 * np.sum(x**2, axis=-1)
    return s + q  # lower is better

def bat_algorithm(func, n_bats=60, max_iter=350, fmin=0.0, fmax=2.0, alpha=0.9, gamma=0.9):
    dim = 3
    lb, ub = -5.0, 5.0

    # Initialize population
    X = np.random.uniform(lb, ub, size=(n_bats, dim))
    V = np.zeros((n_bats, dim))
    Q = np.zeros(n_bats)  # frequencies

    # Loudness and pulse rate
    r0 = np.random.uniform(0, 1, size=n_bats)
    A = np.ones(n_bats) * 0.9
    r = r0.copy()

    # Evaluate initial population
    fitness = func(X)
    best_idx = np.argmin(fitness)
    best = X[best_idx].copy()
    best_f = fitness[best_idx]

    history_best = [best_f]

    # Main loop
    for t in range(max_iter):
        A_mean = np.mean(A)

        for i in range(n_bats):
            # Update frequency
            Q[i] = fmin + np.random.rand() * (fmax - fmin)

            # Update velocity and position
            V[i] = V[i] + (X[i] - best) * Q[i]
            X_new = X[i] + V[i]
            X_new = np.clip(X_new, lb, ub)

            # Random local search with pulse rate r
            if np.random.rand() > r[i]:
                eps = np.random.uniform(-1, 1, size=dim)
                X_new = best + eps * A_mean

            # Evaluate new candidate
            Fnew = func(X_new.reshape(1, -1))[0]

            # Accept new solution
            if (Fnew <= fitness[i]) and (np.random.rand() < A[i]):
                X[i] = X_new
                fitness[i] = Fnew
                A[i] = alpha * A[i]           # decrease loudness
                r[i] = r0[i] * (1 - np.exp(-gamma * t)) # increase pulse rate

            # Update global best
            if Fnew < best_f:
                best = X_new.copy()
                best_f = Fnew

        history_best.append(best_f)

    return best, best_f, X, fitness, history_best

best, best_f, final_X, final_fitness, history = bat_algorithm(test_function)

print("=======================================")
print(" BEST SOLUTION FOUND (x, y, z)")
print("=======================================")
print(best)
print("\nBest fitness:", best_f)

#Plot 1 — Convergence curve
plt.figure(figsize=(8, 5))
plt.plot(history)
plt.savefig("convergence_plot.png", dpi=200)
plt.xlabel("Iteration")
plt.ylabel("Best Fitness (lower = better)")
plt.title("Bat Algorithm Convergence")
plt.grid(True)
plt.tight_layout()
plt.show()


#Plot 2 — Final bat positions in 3D
fig = plt.figure(figsize=(8, 6))    
ax = fig.add_subplot(111, projection="3d")
scatter = ax.scatter(final_X[:, 0], final_X[:, 1], final_X[:, 2],
                     c=final_fitness, marker='x')

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Final Bat Positions (color = fitness)")
plt.tight_layout()
plt.savefig("final_positions.png", dpi=200)
plt.show()


top_idx = np.argsort(final_fitness)[:5]
print("\n=======================================")
print(" TOP 5 FINAL BATS (fitness + position)")
print("=======================================")
for idx in top_idx:
    print(final_fitness[idx], final_X[idx])