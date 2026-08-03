import matplotlib.pyplot as plt
import numpy as np

# Coordenadas aproximadas de la forma REAL de Monaco
x = [0, 20, 40, 55, 70, 80, 90, 85, 70, 50, 30, 10, -10, -20, -30, -20, -10, 0]
y = [0, 5, 15, 30, 50, 70, 85, 100, 110, 105, 90, 70, 60, 40, 20, 5, -5, 0]
speed = [280, 250, 180, 120, 90, 100, 150, 200, 220, 180, 100, 80, 90, 130, 180, 250, 280, 280]

points = np.array([x, y]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)

from matplotlib.collections import LineCollection

fig, ax = plt.subplots(figsize=(10,8))
fig.patch.set_facecolor('#0a0a23')
ax.set_facecolor('#0a0a23')

norm = plt.Normalize(min(speed), max(speed))
lc = LineCollection(segments, cmap='plasma', norm=norm)
lc.set_array(np.array(speed))
lc.set_linewidth(6)

ax.add_collection(lc)
ax.autoscale()
ax.axis('equal')
ax.axis('off')

cbar = plt.colorbar(lc, ax=ax)
cbar.set_label('Velocidad km/h', color='white')
cbar.ax.yaxis.set_tick_params(color='white')
plt.setp(plt.getp(cbar.ax, 'yticklabels'), color='white')

plt.title('VER - Monaco 2023 Q - Velocidad', color='white', fontsize=16, pad=20)
plt.savefig("monaco_2023.png", dpi=300, bbox_inches='tight', facecolor='#0a0a23')
print("Listo! monaco_2023.png creado sin fastf1")