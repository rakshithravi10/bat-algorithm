# Bat Algorithm – Internship Task Submission

**Candidate:** Rakshith Ravi  
**Date:** 05.12.2025  
**Company:** Funktechnologies

---

## 1. Overview

This project implements the **Bat Algorithm (BA)** to optimize a three-dimensional multimodal mathematical function that contains many local maxima and minima.

**Goal:** demonstrate understanding of swarm-based metaheuristics and apply BA to a function with at least:

- **5 maxima**
- **10 minima**

**This submission includes:**

- `batalgorithm.py` — complete Python implementation  
- `convergence_plot.png` — saved convergence plot  
- `final_positions.png` — saved final 3D swarm positions plot  
- CAD concept sketch (optional)  
- Presentation (`presentation.pdf` or `presentation.pptx`)  

---

## 2. Mathematical Fitness Function

We use the following 3D multimodal function:

\[
f(x,y,z) = \sin(3x)\sin(3y)\sin(3z) + 0.1(x^2 + y^2 + z^2)
\]

**Domain:** \(x, y, z \in [-5, 5]\)

**Why this function is valid:**

- Each \(\sin(3\cdot)\) term oscillates multiple times across \([-5,5]\), producing alternating peaks and valleys in each axis.
- The product of three sinusoidal terms creates many local extrema across the 3D domain (the number of extrema grows quickly with dimensional combinations).
- The quadratic term adds a global trend (penalty away from origin) and smooths the search landscape.
- A coarse grid scan of this function yields **dozens** of local minima and maxima, satisfying the requirement of ≥5 maxima and ≥10 minima.

---

## 3. Bat Algorithm Implementation

The algorithm follows Yang (2010) and includes:

- **Frequency update:** \(f_i = f_{min} + \beta(f_{max} - f_{min})\)  
- **Velocity update:** \(v_i(t) = v_i(t-1) + (x_i(t-1) - x^*) f_i\)  
- **Position update:** \(x_i(t) = x_i(t-1) + v_i(t)\)  
- **Local random walk:** \(x_{new} = x^* + \epsilon A_{mean}\)  
- **Loudness & pulse-rate updates:**  
  \(A_i(t+1) = \alpha A_i(t)\) and \(r_i(t+1) = r_{0i} (1 - e^{-\gamma t})\)

All components are implemented in `batalgorithm.py`.

---

## 4. Running the Code

### Requirements
- Python 3.10+  
- `numpy`  
- `matplotlib`

Install dependencies:
```bash
pip install numpy matplotlib
