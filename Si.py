import tkinter as tk
from tkinter import messagebox
import math

def calculate_interest():
    """Calculates simple and compound interest based on user inputs."""
    try:
        P = float(principal_entry.get())
        T = float(time_entry.get())
        R = float(rate_entry.get())

        if P <= 0 or T <= 0 or R <= 0:
            messagebox.showerror("Invalid Input", "Principal, time, and rate must all be positive numbers.")
            return

        # Calculate Simple Interest (SI)
        simple_interest = (P * T * R) / 100

        # Calculate Compound Interest (CI)
        # A = P(1 + R/100)^T
        # CI = A - P
        amount = P * math.pow((1 + R / 100), T)
        compound_interest = amount - P

        # Update the result labels with rounded values
        si_result_label.config(text=f"Simple Interest: ₹{simple_interest:.2f}")
        ci_result_label.config(text=f"Compound Interest: ₹{compound_interest:.2f}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numerical values for all fields.")

# --- Setting up the main application window ---
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("400x300") # Set the window size

# --- Create and place widgets (Labels and Entry fields) ---

# Principal Amount
principal_label = tk.Label(root, text="Principal Amount (₹):")
principal_label.grid(row=0, column=0, padx=10, pady=10, sticky='e')
principal_entry = tk.Entry(root)
principal_entry.grid(row=0, column=1, padx=10, pady=10)

# Time Period
time_label = tk.Label(root, text="Time Period (Years):")
time_label.grid(row=1, column=0, padx=10, pady=10, sticky='e')
time_entry = tk.Entry(root)
time_entry.grid(row=1, column=1, padx=10, pady=10)

# Rate of Interest
rate_label = tk.Label(root, text="Rate of Interest (% p.a.):")
rate_label.grid(row=2, column=0, padx=10, pady=10, sticky='e')
rate_entry = tk.Entry(root)
rate_entry.grid(row=2, column=1, padx=10, pady=10)

# --- Create and place the Calculate Button ---
calculate_button = tk.Button(root, text="Calculate Interest", command=calculate_interest)
calculate_button.grid(row=3, column=0, columnspan=2, pady=20)

# --- Create and place Result Labels ---
si_result_label = tk.Label(root, text="Simple Interest: ₹0.00", font=("Helvetica", 12, "bold"))
si_result_label.grid(row=4, column=0, columnspan=2, pady=5)

ci_result_label = tk.Label(root, text="Compound Interest: ₹0.00", font=("Helvetica", 12, "bold"))
ci_result_label.grid(row=5, column=0, columnspan=2, pady=5)

# --- Start the Tkinter event loop ---
root.mainloop()