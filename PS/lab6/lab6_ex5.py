# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:19:12 2026

@author: Lenovo
"""

import numpy as np
import matplotlib.pyplot as plt

def fereastra_dreptunghiulara(N):
    return np.ones(N)

def fereastra_hanning(N):
    n = np.arange(N)
    return 0.5 * (1 - np.cos(2 * np.pi * n / N))

Nw = 200
Fs = 1000.0
f = 100.0
A = 1.0
phi = 0.0
n = np.arange(Nw)
t = n / Fs
x = A * np.sin(2 * np.pi * f * t + phi)
w1 = fereastra_dreptunghiulara(Nw)
w2 = fereastra_hanning(Nw)
x1 = x * w1
x2 = x * w2

fig, axes = plt.subplots(3, 1, figsize=(10, 8))
axes[0].plot(t, x)
axes[0].set_title('semnal original')
axes[1].plot(t, x1)
axes[1].set_title('fereastra dreptunghiulara')
axes[2].plot(t, x2)
axes[2].set_title('fereastra Hanning')
for ax in axes:
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('ex5.pdf')
plt.show()