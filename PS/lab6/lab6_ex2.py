# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:19:11 2026

@author: Lenovo
"""

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(0)
N = 100
x0 = np.random.randn(N)
xs = [x0]
x = x0
for _ in range(3):
    x = np.convolve(x, x, 'full')
    xs.append(x)

fig, axes = plt.subplots(4, 1, figsize=(10, 10))
for i, (ax, xi) in enumerate(zip(axes, xs)):
    ax.plot(xi)
    ax.set_title(f'iteratia {i}')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('ex2_random.pdf')
plt.show()

x0 = np.zeros(N)
x0[40:60] = 1.0
xs = [x0]
x = x0
for _ in range(3):
    x = np.convolve(x, x, 'full')
    xs.append(x)

fig, axes = plt.subplots(4, 1, figsize=(10, 10))
for i, (ax, xi) in enumerate(zip(axes, xs)):
    ax.plot(xi)
    ax.set_title(f'iteratia {i}')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('ex2_block.pdf')
plt.show()