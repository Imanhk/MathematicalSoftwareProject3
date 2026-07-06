import numpy as np
from scipy.integrate import trapezoid, simpson, fixed_quad, quad

def f(x):
    return np.exp(x**2)

a = 0.0
b = 1.0
n_points = 100

x = np.linspace(a, b, n_points + 1)
y = f(x)

trapz_result = trapezoid(y, x)

simp_result = simpson(y, x=x)

gauss_result, _ = fixed_quad(f, a, b, n=5)

exact_result, _ = quad(f, a, b)

print(f"Exact Value (Reference): {exact_result:.15f}")
print("-" * 40)
print(f"1. Trapezoidal Rule (n={n_points}):  {trapz_result:.15f}")
print(f"2. Simpson's Rule (n={n_points}):    {simp_result:.15f}")
print(f"3. Gaussian Quadrature (n=5):  {gauss_result:.15f}")

print("-" * 40)
print(f"Error Trapezoidal: {abs(exact_result - trapz_result):.2e}")
print(f"Error Simpson:     {abs(exact_result - simp_result):.2e}")
print(f"Error Gaussian:    {abs(exact_result - gauss_result):.2e}")