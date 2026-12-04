# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:19:12 2026

@author: Lenovo
"""

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(2)
n = 20
d = 7
k = np.arange(n)
x = np.random.randn(n) + np.sin(2 * np.pi * 3 * k / n)
y = np.roll(x, d)
X = np.fft.fft(x)
Y = np.fft.fft(y)
c1 = np.fft.ifft(X * Y)
c2 = np.fft.ifft(Y / X)

print(d)
print(np.argmax(np.abs(c1)))
print(np.argmax(np.abs(c2)))

fig, axes = plt.subplots(2, 1, figsize=(10, 8))
axes[0].stem(np.arange(n), np.real(c1), basefmt='C0-')
axes[0].set_title('ifft(fft(x)*fft(y))')
axes[0].grid(True, alpha=0.3)
axes[1].stem(np.arange(n), np.real(c2), basefmt='C1-')
axes[1].set_title('ifft(fft(y)/fft(x))')
axes[1].grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('ex4.pdf')
plt.show()