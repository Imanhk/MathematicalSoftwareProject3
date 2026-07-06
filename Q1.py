import numpy as np
from scipy.interpolate import lagrange, CubicSpline

x = np.array([1, 2, 3, 4, 5, 6])
y = np.array([1, 3, 5, 8, 5, 2])

poly = lagrange(x, y)
cs = CubicSpline(x, y)

print(f"Lagrange Iterpolate:\n {poly}\n")
print(f"Spline Iterpolate:\n ")
for i in range(len(x)-1):
    a, b, c, d = cs.c[:, i]
    print(f"[{x[i]}, {x[i+1]}]:")
    print(f"S(x) = {a:.2f}(x-{x[i]})^3 + {b:.2f}(x-{x[i]})^2 + {c:.2f}(x-{x[i]}) + {d:.2f}")
    print()