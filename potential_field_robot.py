import numpy as np
import matplotlib.pyplot as plt


width, height = 50, 50
P = np.zeros((width, height))

for i in range(width):
    P[i,:] = width - i


for _ in range(10):
    x0, y0 = np.random.randint(0, width), np.random.randint(0, height)
    for i in range(width):
        for j in range(height):
            P[i,j] += np.exp(-((i-x0)**2 + (j-y0)**2)/10)


x, y = np.random.randint(0, width//4), np.random.randint(0, height)
trajectory = [(x,y)]

dt = 0.1


for step in range(500):
    vx = P[x,y] - P[min(x+1, width-1), y]
    vy = P[x,y] - P[x, min(y+1, height-1)]

    norm = np.sqrt(vx**2 + vy**2)
    if norm != 0:
        vx /= norm
        vy /= norm

    x += int(vx * dt * 10)
    y += int(vy * dt * 10)
    x = max(0, min(width-1, x))
    y = max(0, min(height-1, y))
    trajectory.append((x,y))


traj_x = [p[0] for p in trajectory]
traj_y = [p[1] for p in trajectory]

plt.imshow(P.T, origin='lower', cmap='hot')
plt.plot(traj_x, traj_y, 'b.-')
plt.title("Potential field control")
plt.show()
