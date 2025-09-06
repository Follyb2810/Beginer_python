import numpy as np

a = 1
b = 2
c = 5

d = b**2 - 4*a*c

# Use np.lib.scimath.sqrt to handle complex numbers safely
sqrt_d = np.lib.scimath.sqrt(d)

root1 = (-b + sqrt_d) / (2*a)
root2 = (-b - sqrt_d) / (2*a)

print("Roots are:", root1, "and", root2)

#? 
def solve_quadratic(a, b, c):
    if a == 0:
        raise ValueError("Not a quadratic equation (a cannot be 0).")

    # Discriminant
    d = b**2 - 4*a*c

    # Use scimath.sqrt to handle complex roots too
    sqrt_d = np.lib.scimath.sqrt(d)

    root1 = (-b + sqrt_d) / (2*a)
    root2 = (-b - sqrt_d) / (2*a)

    return root1, root2

# Example usage:
r1, r2 = solve_quadratic(1, -3, 2)   # Real roots
print("Roots:", r1, "and", r2)

r1, r2 = solve_quadratic(1, 2, 5)    # Complex roots
print("Roots:", r1, "and", r2)


#? 3

a = np.ones(1000)
b = np.random.randn(1000)
c = np.random.randn(1000)

discriminants = b**2 - 4*a*c
roots = [((-b[i] + np.sqrt(discriminants[i])) / (2*a[i]),
          (-b[i] - np.sqrt(discriminants[i])) / (2*a[i]))
         for i in range(1000)]


