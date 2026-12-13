import matplotlib.pyplot as plt 
import numpy as np 
from matplotlib.animation import FuncAnimation

##
n_points = 500
size = 400
delta = 5
dt = .8
sigma = delta**2 * dt  # std of each step
color = "#7CB9E8"
##

x = np.zeros(n_points)
y = np.zeros(n_points)

fig, ax = plt.subplots()

points, = ax.plot(x, y, 'o', c=color)


def init_motion():
    ax.set_xlim([-size, size])
    ax.set_ylim([-size, size])

    ax.axis("off")
#    ax.set_title('Brownian motion')

    return points,


def motion(frame):
    global x, y
    dx = np.random.randn(n_points) * sigma
    dy = np.random.randn(n_points) * sigma

    x += dx 
    y += dy

    # reflect at all four boundaries
    x[:] = np.where(x >= size, 2 * size - x, x)
    x[:] = np.where(x <= -size, -2 * size - x, x)
    y[:] = np.where(y >= size, 2 * size - y, y)
    y[:] = np.where(y <= -size, -2 * size - y, y)

    points.set_data(x, y)
    return points,


animation = FuncAnimation(
    fig,
    motion,
    frames=100,  # without a limit save() never returns
    interval=1,
    init_func=init_motion,
    blit=True
    )

# plt.show()
animation.save("brownian_motion.gif", writer="imagemagick")
