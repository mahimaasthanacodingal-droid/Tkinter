import tkinter as tk
from datetime import date

def calculate_age():
    try:
        # Get date of birth from entry field
        dob_str = entry_dob.get()
        
        # Parse the date string (assuming YYYY-MM-DD format)
        dob_year, dob_month, dob_day = map(int, dob_str.split('-'))
        dob = date(dob_year, dob_month, dob_day)
        
        # Get current date
        today = date.today()
        
        # Calculate age
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        
        # Display the result
        label_result.config(text=f"You are {age} years old.")

    except ValueError:
        label_result.config(text="Invalid date format. Please use YYYY-MM-DD.")

# Create the main window
root = tk.Tk()
root.title("Age Calculator")

# Create and place widgets
label_prompt = tk.Label(root, text="Enter your date of birth (YYYY-MM-DD):")
label_prompt.pack(pady=10)

entry_dob = tk.Entry(root, width=20)
entry_dob.pack(pady=5)

button_calculate = tk.Button(root, text="Calculate Age", command=calculate_age)
button_calculate.pack(pady=10)

label_result = tk.Label(root, text="")
label_result.pack(pady=10)

root.mainloop()