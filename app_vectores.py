import streamlit as st
import matplotlib.pyplot as plt
import math

st.title("Suma de n vectores - Método del triángulo")

# Pedir al usuario la cantidad de vectores
n = st.number_input("¿Cuántos vectores deseas sumar?", min_value=2, step=1)

vectores = []

st.write("Ingresa los vectores (x, y):")
for i in range(int(n)):
    col1, col2 = st.columns(2)
    with col1:
        x = st.number_input(f"Vector {i+1} - x", value=0.0, key=f"x{i}")
    with col2:
        y = st.number_input(f"Vector {i+1} - y", value=0.0, key=f"y{i}")
    vectores.append([x, y])

if st.button("Calcular suma"):
    # Calcular resultante
    resultado = [sum(v[0] for v in vectores), sum(v[1] for v in vectores)]
    magnitud = math.sqrt(resultado[0]**2 + resultado[1]**2)
    angulo = math.degrees(math.atan2(resultado[1], resultado[0]))

    st.write(f"**Vector resultante:** {resultado}")
    st.write(f"**Magnitud:** {magnitud:.2f}")
    st.write(f"**Ángulo respecto al eje X:** {angulo:.2f}°")

    # Graficar método del triángulo
    plt.figure(figsize=(8,8))
    plt.axhline(0, color='gray', linewidth=0.8)
    plt.axvline(0, color='gray', linewidth=0.8)

    origen = [0, 0]
    colores = ['r', 'g', 'b', 'c', 'm', 'y', 'orange', 'purple', 'brown', 'pink']

    for i, v in enumerate(vectores):
        plt.quiver(origen[0], origen[1], v[0], v[1],
                   angles='xy', scale_units='xy', scale=1,
                   color=colores[i % len(colores)],
                   label=f'Vector {i+1}', width=0.01, headwidth=5)
        plt.plot([origen[0], origen[0]+v[0]], [origen[1], origen[1]+v[1]], 'k--', alpha=0.5)
        origen[0] += v[0]
        origen[1] += v[1]

    # Vector resultante
    plt.quiver(0, 0, resultado[0], resultado[1],
               angles='xy', scale_units='xy', scale=1,
               color='black', linewidth=2,
               label=f'Resultante ({magnitud:.2f}, {angulo:.2f}°)',
               width=0.012, headwidth=7)

    # Ajuste automático de límites
    todos_x = [0] + [sum(v[0] for v in vectores[:i+1]) for i in range(len(vectores))] + [resultado[0]]
    todos_y = [0] + [sum(v[1] for v in vectores[:i+1]) for i in range(len(vectores))] + [resultado[1]]
    margen_x = (max(todos_x) - min(todos_x)) * 0.2
    margen_y = (max(todos_y) - min(todos_y)) * 0.2
    plt.xlim(min(todos_x) - margen_x, max(todos_x) + margen_x)
    plt.ylim(min(todos_y) - margen_y, max(todos_y) + margen_y)

    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.gca().set_aspect('equal', adjustable='box')
    st.pyplot(plt)