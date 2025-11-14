import numpy as np
import matplotlib.pyplot as plt
import sys

# Entrada do usuário
f_str = input("Digite a função f(x, y) (ex: x + y, ou y - x**2 + 1): ")
g_str = input("Digite a SOLUÇÃO EXATA y(x) (ex: 2*np.exp(x) - x - 1): ")

x0 = float(input("Digite o valor inicial x0 (a): "))
y0 = float(input("Digite o valor inicial y0: "))
b = float(input("Digite o valor final do intervalo b: "))
h = float(input("Digite o tamanho do passo h: "))

# Definição das funções
def f(x, y):
    """Função f(x, y) da EDO y' = f(x,y)."""
    return eval(f_str, {'__builtins__': None}, {'x': x, 'y': y, 'np': np})


def g(x):
    """Função solução exata y(x)."""
    return eval(g_str, {'__builtins__': None}, {'x': x, 'np': np})


# Preparação do método de Euler
m = int(round((b - x0) / h))

if m <= 0:
    print("Erro: número de passos inválido. Verifique x0, b e h.")
    sys.exit()

# vetor de x com passo exato h
x_j = x0 + np.arange(m + 1) * h

# vetor y
y_j = np.zeros(m + 1)
y_j[0] = y0

# Cálculo pelo método de Euler
for j in range(m):
    y_j[j+1] = y_j[j] + h * f(x_j[j], y_j[j])

# Avaliação da solução exata
try:
    y_exata_j = g(x_j)
except:
    print("Erro ao avaliar a solução exata g(x). Verifique a expressão.")
    sys.exit()

erro_j = np.abs(y_j - y_exata_j)


# Tabela de resultados
print("\n   Resultados (Método de Euler)   ")
print(f"{'j':>3} {'x_j':>10} {'y_j (Aprox)':>15} {'y(x_j) (Exata)':>18} {'|Erro|':>12}")
print("-" * 63)

for j in range(m + 1):
    print(f"{j:3d} {x_j[j]:10.4f} {y_j[j]:15.6f} {y_exata_j[j]:18.6f} {erro_j[j]:12.6e}")

print("-" * 63)
print(f"Número de passos (m): {m}")
print(f"Passo usado (h): {h}")

# Gráfico
plt.figure(figsize=(10, 6))
plt.plot(x_j, y_j, 'o--', label='Euler (Aproximação)')

# gráfico suave da solução exata
x_suave = np.linspace(x0, b, 500)
y_exata_suave = g(x_suave)
plt.plot(x_suave, y_exata_suave, '-', label='Solução Exata')

plt.xlabel('x')
plt.ylabel('y')
plt.title(f'Método de Euler para y\' = f(x,y) com h = {h}')
plt.grid(True)
plt.legend()
plt.show()
