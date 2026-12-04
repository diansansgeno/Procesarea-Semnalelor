# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:19:11 2026

@author: Lenovo
"""

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)
N = 8
p = np.random.randint(-5, 6, N + 1)
q = np.random.randint(-5, 6, N + 1)
r_direct = np.convolve(p, q, 'full')
L = len(p) + len(q) - 1
nfft = 1
while nfft < L:
    nfft *= 2
P = np.fft.fft(p, nfft)
Q = np.fft.fft(q, nfft)
r_fft = np.fft.ifft(P * Q)
r_fft = np.round(r_fft[:L].real).astype(int)

print(p)
print(q)
print(r_direct)
print(r_fft)
print(np.max(np.abs(r_direct - r_fft)))

fig, ax = plt.subplots(figsize=(10, 5))
ax.stem(np.arange(len(r_direct)), r_direct, linefmt='C0-', markerfmt='C0o', basefmt='C0-', label='convolutie')
ax.stem(np.arange(len(r_fft)), r_fft, linefmt='C1--', markerfmt='C1x', basefmt='C1-', label='fft')
ax.set_xlabel('coeficient')
ax.set_ylabel('valoare')
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig('ex3.pdf')
plt.show()