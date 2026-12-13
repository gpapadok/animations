import matplotlib.pyplot as plt 
import numpy as np 
from matplotlib.animation import FuncAnimation

###
T = 5 * np.pi
Tp = 3 * T / 4
A = 1
f0 = 1 / T
N_HARMONICS = 100

color = '#36454F'
###


a0 = A * Tp / T

# 10 ** 5 points is plenty to resolve the 100th harmonic (~100 samples/period)
x = np.linspace(-10 * np.pi, 10 * np.pi, num=10 ** 5)


def a_n(n):
    return 2 * A / (n * np.pi) * np.sin(n * np.pi * Tp / T)


# partial sums of the Fourier series, one row per frame
partial_sums = np.empty((N_HARMONICS, x.size))
y = np.zeros_like(x) + a0
for n in range(1, N_HARMONICS + 1):
    y += a_n(n) * np.cos(n * 2 * np.pi * f0 * x)
    partial_sums[n - 1] = y


fig, ax = plt.subplots()

line, = ax.plot(x, partial_sums[0], c=color)
title = ax.text(.5, 1.19, '', ha='center')

# fixed y-limits covering every frame (same margins as autoscaling)
lo, hi = partial_sums.min(), partial_sums.max()
pad = .05 * (hi - lo)
ax.set_ylim(lo - pad, hi + pad)
ax.axis('off')


def update(frame):
    line.set_ydata(partial_sums[frame])
    title.set_text(f'n harmonics={frame + 1}')
    return line, title


animation = FuncAnimation(
    fig,
    update,
    frames=N_HARMONICS,
    repeat=False
    )

# plt.show()
animation.save("pulse.gif", writer="imagemagick")
