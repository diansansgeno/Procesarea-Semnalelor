# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:19:11 2026

@author: Lenovo
"""

import numpy as np
import matplotlib.pyplot as plt

B = 1.0
t = np.linspace(-3, 3, 4001)
x = np.sinc(B * t) ** 2
Fss = [1.0, 1.5, 2.0, 4.0]

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

for ax, Fs in zip(axes.ravel(), Fss):
    T = 1.0 / Fs
    n = np.arange(np.ceil(-3 / T), np.floor(3 / T) + 1)
    ts = n * T
    xs = np.sinc(B * ts) ** 2
    xhat = np.sum(xs[:, None] * np.sinc((t[None, :] - ts[:, None]) / T), axis=0)
    ax.plot(t, x, 'k-', label='x(t)=sinc^2(Bt)')
    ax.stem(ts, xs, linefmt='C1-', markerfmt='C1o', basefmt='C1-', label='x[n]')
    ax.plot(t, xhat, 'g--', label='xhat(t)')
    ax.set_title(f'Fs={Fs:.2f} Hz')
    ax.set_xlabel('t [s]')
    ax.set_ylabel('Amplitudine')
    ax.set_xlim(-3, 3)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)

plt.tight_layout()
plt.savefig('ex1.pdf')
plt.show()