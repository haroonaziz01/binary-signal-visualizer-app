import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# ----------------- Encoding Functions -----------------
def unipolar(binary):
    return [1 if b == '1' else 0 for b in binary]

def nrz_l(binary):
    return [1 if b == '1' else -1 for b in binary]

def nrz_i(binary):
    signal = []
    last = 1
    for b in binary:
        if b == '1':
            last *= -1
        signal.append(last)
    return signal

def rz(binary):
    signal = []
    for b in binary:
        if b == '1':
            signal.extend([1, 0])
        else:
            signal.extend([-1, 0])
    return signal

def manchester(binary):
    signal = []
    for b in binary:
        if b == '1':
            signal.extend([1, -1])
        else:
            signal.extend([-1, 1])
    return signal

def diff_manchester(binary):
    signal = []
    last = 1
    for b in binary:
        if b == '0':
            last *= -1
        signal.extend([last, -last])
    return signal

def ami(binary):
    signal = []
    last = -1
    for b in binary:
        if b == '1':
            last *= -1
            signal.append(last)
        else:
            signal.append(0)
    return signal

def b8zs(binary):
    return ami(binary)

def hdb3(binary):
    return ami(binary)

encoding_funcs = {
    "Unipolar": unipolar,
    "NRZ-L": nrz_l,
    "NRZ-I": nrz_i,
    "RZ": rz,
    "Manchester": manchester,
    "Differential Manchester": diff_manchester,
    "AMI": ami,
    "B8ZS": b8zs,
    "HDB3": hdb3
}

# ----------------- GUI Function -----------------
def generate_signal():
    binary = binary_input.get().strip()
    encoding = encoding_var.get()

    if not binary or any(b not in "01" for b in binary):
        messagebox.showerror("Error", "⚠ Please enter a valid binary sequence!")
        return

    signal = encoding_funcs[encoding](binary)

    fig.clear()
    ax = fig.add_subplot(111)

    t = np.arange(0, len(signal))
    ax.step(t, signal, where='post', color="#ff6600", linewidth=2)

    ax.set_ylim(-2, 2)
    ax.set_title(f"{encoding} Encoding", fontsize=16, fontweight="bold", color="white")
    ax.grid(True, color="gray", linestyle="--", alpha=0.6)
    ax.set_facecolor("#2b2b2b")

    # Set tick colors to white for visibility on dark background
    ax.tick_params(colors='white')

    fig.patch.set_facecolor("#2b2b2b")
    canvas.draw()

# ----------------- Tkinter UI -----------------
root = tk.Tk()
root.title("Developed By Khawaja Haroon Aziz")
root.geometry("900x650")

# Dark theme defaults
fg_color = "white"
bg_color = "#1e1e1e"
bg_plot = "#2b2b2b"
root.config(bg=bg_color)

# Title
title_label = tk.Label(root, text="📊 Binary Signal Visualizer",
         font=("Arial", 20, "bold"), fg=fg_color, bg=bg_color)
title_label.pack(pady=15)

# Binary Input
input_label = tk.Label(root, text="Enter Binary Sequence:", font=("Arial", 14), fg=fg_color, bg=bg_color)
input_label.pack()
binary_input = tk.Entry(root, font=("Arial", 14), width=35, bg="#333333", fg=fg_color, relief="solid", borderwidth=2)
binary_input.pack(pady=5)

# Encoding Selection
encoding_label = tk.Label(root, text="Select Encoding:", font=("Arial", 14), fg=fg_color, bg=bg_color)
encoding_label.pack(pady=5)
encoding_var = tk.StringVar(value="Unipolar")

style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox",
                fieldbackground="#333333",
                background="#333333",
                foreground="white")
style.map('TCombobox',
          fieldbackground=[('readonly', '#333333')],
          foreground=[('readonly', 'white')])

encoding_dropdown = ttk.Combobox(root, textvariable=encoding_var, values=list(encoding_funcs.keys()),
                                 state="readonly", font=("Arial", 12))
encoding_dropdown.pack(pady=5)

# Generate Button
generate_btn = tk.Button(root, text=" Generate Signal", command=generate_signal,
                         font=("Arial", 14, "bold"), bg="#28a745", fg="white",
                         relief="raised", activebackground="#218838", activeforeground="white")
generate_btn.pack(pady=15)

# Plot Area
fig = plt.Figure(figsize=(8, 4), dpi=100, facecolor=bg_plot)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=10)

root.mainloop()
