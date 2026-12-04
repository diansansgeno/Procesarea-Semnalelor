# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:19:16 2026

@author: Lenovo
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import kagglehub
from scipy.signal import butter, cheby1, filtfilt, freqz

dataset_path = kagglehub.dataset_download("lampubhutia/bullettrain-timeseries-data")
csv_path = Path(dataset_path) / "Train.csv"
df = pd.read_csv(csv_path)

date_col = 'Datetime'
value_col = 'Count'
df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
df = df.dropna(subset=[date_col]).sort_values(date_col).reset_index(drop=True)
start = df[date_col].iloc[0]
mask = (df[date_col] >= start) & (df[date_col] < start + pd.Timedelta(days=3))
x = df.loc[mask, value_col].to_numpy(dtype=float)
if len(x) < 72:
    x = df[value_col].to_numpy(dtype=float)[:72]
x = x[:72]

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, label='semnal brut')
for w in [5, 9, 13, 17]:
    ma = np.convolve(x, np.ones(w), 'valid') / w
    ax.plot(np.arange(len(ma)), ma, label=f'medie alunecatoare w={w}')
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig('ex6_moving_average.pdf')
plt.show()

Fs = 1.0
fc = 0.1
Wn = fc / (Fs / 2)
print(fc)
print(fc / 3600.0)
print(Wn)

b_b, a_b = butter(5, Wn, btype='low')
b_c, a_c = cheby1(5, 5, Wn, btype='low')
y_b = filtfilt(b_b, a_b, x)
y_c = filtfilt(b_c, a_c, x)

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, label='semnal brut')
ax.plot(y_b, label='Butterworth')
ax.plot(y_c, label='Chebyshev')
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig('ex6_filters.pdf')
plt.show()

wb, hb = freqz(b_b, a_b)
wc, hc = freqz(b_c, a_c)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(wb, 20 * np.log10(np.abs(hb)), label='Butterworth')
ax.plot(wc, 20 * np.log10(np.abs(hc)), label='Chebyshev')
ax.set_xlabel('frecventa normalizata')
ax.set_ylabel('amplitudine [dB]')
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig('ex6_freqz.pdf')
plt.show()

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, label='semnal brut')
for order in [2, 10]:
    b_b2, a_b2 = butter(order, Wn, btype='low')
    b_c2, a_c2 = cheby1(order, 5, Wn, btype='low')
    ax.plot(filtfilt(b_b2, a_b2, x), label=f'Butterworth ordin {order}')
    ax.plot(filtfilt(b_c2, a_c2, x), label=f'Chebyshev ordin {order}')
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig('ex6_orders.pdf')
plt.show()

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, label='semnal brut')
for rp in [1, 5, 10, 20]:
    b_c3, a_c3 = cheby1(5, rp, Wn, btype='low')
    ax.plot(filtfilt(b_c3, a_c3, x), label=f'Chebyshev rp={rp} dB')
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig('ex6_rp.pdf')
plt.show()