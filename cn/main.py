import numpy as np
import matplotlib.pyplot as plt

# --- 1. RECEBER DADOS E FUNÇÕES DO USUÁRIO ---

# Funções f(x, y) e g(x) (Solução Exata)
# Requisito 4: Encontrar a solução exata y(x) com auxílio do WolframAlpha e inseri-la aqui.
f_str = input("Digite a função f(x, y) (ex: x + y, ou y - x**2 + 1): ")
# A solução exata y(x) deve ser obtida pelo usuário, por exemplo, usando o WolframAlpha.
g_str = input("Digite a SOLUÇÃO EXATA y(x) (ex: 2*np.exp(x) - x - 1): ")

# Condições Iniciais e Parâmetros
x0 = float(input("Digite o valor inicial x0 (a): ")) # x0 = a
y0 = float(input("Digite o valor inicial y0: "))
b = float(input("Digite o valor final do intervalo b: ")) # Novo input: b
h = float(input("Digite o tamanho do passo h: "))

# Criar funções f e g a partir do texto digitado
def f(x, y):
    """Função f(x, y) da EDO y' = f(x, y)."""
    # Usa np para funções matemáticas para compatibilidade com numpy arrays (se g_str as usar)
    return eval(f_str, {'__builtins__': None}, {'x': x, 'y': y, 'np': np, 'sin': np.sin, 'cos': np.cos, 'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt, 'power': np.power})

def g(x):
    """Função Solução Exata y(x)."""
    # Usa np para funções matemáticas
    return eval(g_str, {'__builtins__': None}, {'x': x, 'np': np, 'sin': np.sin, 'cos': np.cos, 'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt, 'power': np.power})

# --- 2. CÁLCULO DOS PARÂMETROS E MALHA ---

# Requisito 1: Calcular m = (b - a) / h
m = int(round((b - x0) / h))
if m <= 0:
    print("Erro: O número de passos (m) deve ser um inteiro positivo. Verifique x0, b e h.")
    exit()

# Requisito 2: Considere a malha de [a, b]
x_j = np.linspace(x0, b, m + 1) # Gera m+1 pontos de x0 até b com passo h

# Inicializar vetores para a solução aproximada
y_j = np.zeros(m + 1)
y_j[0] = y0 # Condição inicial y0 = y(x0)

# --- 3. APLICAR O MÉTODO DE EULER ---

# Requisito 3: Calcular recursivamente a sequência {y_j}
# y_{j+1} = y_j + hf(x_j, y_j)
for j in range(m):
    y_j[j+1] = y_j[j] + h * f(x_j[j], y_j[j])

# --- 4. CÁLCULO DA SOLUÇÃO EXATA NA MALHA E ERRO ---

# Requisito 5: Calcular y(x_j) (Solução Exata)
y_exata_j = g(x_j)
erro_j = np.abs(y_j - y_exata_j) # Erro absoluto

# --- 5. MOSTRAR RESULTADOS EM TABELA ---

# Requisito 5: Plotar os dados na tabela
print("\n--- Resultados (Método de Euler) ---")
print(f"{'j':>3} {'x_j':>10} {'y_j (Aprox)':>15} {'y(x_j) (Exata)':>18} {'|Erro|':>10}")
print("-" * 57)
for j in range(m + 1):
    print(f"{j:3d} {x_j[j]:10.4f} {y_j[j]:15.6f} {y_exata_j[j]:18.6f} {erro_j[j]:10.6e}")

print("-" * 57)
print(f"Número de passos (m): {m}")

# --- 6. PLOTAR GRÁFICOS ---

# Requisito 6 (Extra): Plotar os gráficos da solução exata y(x) e da poligonal
plt.figure(figsize=(10, 6))

# Poligonal do Método de Euler (Solução Aproximada)
plt.plot(x_j, y_j, 'o--', color='blue', label='Euler (Poligonal)')

# Solução Exata y(x)
# Gera pontos mais densos para uma curva suave da solução exata
x_suave = np.linspace(x0, b, 500)
y_exata_suave = g(x_suave)
plt.plot(x_suave, y_exata_suave, '-', color='red', label='Solução Exata $y(x)$')

plt.xlabel('$x$')
plt.ylabel('$y$')
plt.title(f'Método de Euler para $y\' = f(x, y)$ com $h={h}$')
plt.grid(True)
plt.legend()
plt.show()

# --- FIM DO CÓDIGO CORRIGIDO ---