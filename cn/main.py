import numpy as np
import matplotlib.pyplot as plt

f_str = input("Digite a função f(x, y) (ex: x + y, ou y - x**2 + 1): ")

g_str = input("Digite a SOLUÇÃO EXATA y(x) (ex: 2*np.exp(x) - x - 1): ")

x0 = float(input("Digite o valor inicial x0 (a): ")) # x0 = a
y0 = float(input("Digite o valor inicial y0: "))
b = float(input("Digite o valor final do intervalo b: ")) # Novo input: b
h = float(input("Digite o tamanho do passo h: "))

def f(x, y):
    """Função f(x, y) da EDO y' = f(x, y)."""
    return eval(f_str, {'__builtins__': None}, {'x': x, 'y': y, 'np': np, 'sin': np.sin, 'cos': np.cos, 'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt, 'power': np.power})

def g(x):
    """Função Solução Exata y(x)."""
    return eval(g_str, {'__builtins__': None}, {'x': x, 'np': np, 'sin': np.sin, 'cos': np.cos, 'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt, 'power': np.power})

m = int(round((b - x0) / h))
if m <= 0:
    print("Erro: O número de passos (m) deve ser um inteiro positivo. Verifique x0, b e h.")
    exit()

x_j = np.linspace(x0, b, m + 1) # Gera m+1 pontos de x0 até b com passo h

y_j = np.zeros(m + 1)
y_j[0] = y0 # Condição inicial y0 = y(x0)

for j in range(m):
    y_j[j+1] = y_j[j] + h * f(x_j[j], y_j[j])

y_exata_j = g(x_j)
erro_j = np.abs(y_j - y_exata_j) # Erro absoluto

print("\n   Resultados (Método de Euler)   ")
print(f"{'j':>3} {'x_j':>10} {'y_j (Aprox)':>15} {'y(x_j) (Exata)':>18} {'|Erro|':>10}")
print("-" * 57)
for j in range(m + 1):
    print(f"{j:3d} {x_j[j]:10.4f} {y_j[j]:15.6f} {y_exata_j[j]:18.6f} {erro_j[j]:10.6e}")

print("-" * 57)
print(f"Número de passos (m): {m}")

plt.figure(figsize=(10, 6))

plt.plot(x_j, y_j, 'o--', color='blue', label='Euler (Poligonal)')

x_suave = np.linspace(x0, b, 500)
y_exata_suave = g(x_suave)
plt.plot(x_suave, y_exata_suave, '-', color='red', label='Solução Exata $y(x)$')

plt.xlabel('$x$')
plt.ylabel('$y$')
plt.title(f'Método de Euler para $y\' = f(x, y)$ com $h={h}$')
plt.grid(True)
plt.legend()
plt.show()