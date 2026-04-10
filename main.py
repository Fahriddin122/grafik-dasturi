import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# Sayt sarlavhasi
st.title("Matematik Funksiyalar Grafik Konstruktori")

# Yon paneldagi sozlamalar
st.sidebar.header("Grafik parametrlarini sozlang")
a = st.sidebar.slider("Kvadratik koeffitsiyent (a):", -10, 10, 1)
b = st.sidebar.slider("Chiziqli koeffitsiyent (b):", -10, 10, 0)
c = st.sidebar.slider("Ozod had (c):", -10, 10, 0)

# Grafik uchun ma'lumotlar
x = np.linspace(-10, 10, 400)
y = a * (x**2) + b*x + c

# Grafikni chizish
fig, ax = plt.subplots()
ax.plot(x, y, label=f"y = {a}x² + {b}x + {c}", color="blue")
ax.axhline(0, color='black', linewidth=1)
ax.axvline(0, color='black', linewidth=1)
ax.grid(True, linestyle='--')
ax.legend()

# Saytda grafikni ko'rsatish
st.pyplot(fig)

st.write("Ushbu sayt orqali siz kvadratik funksiyaning o'zgarishini kuzatishingiz mumkin.")
