import tkinter as tk
from tkinter import ttk
# === Dark Mode Colors ===
dark_bg = "#2e2e2e"
dark_fg = "#ffffff"
button_bg = "#444444"
entry_bg = "#3e3e3e"
highlight_color = "#5e5e5e"


# Conversion function
def convert():
    try:
        val = float(entry.get())
        choice = conversion_choice.get()
        result = None

        if choice == "Kilometers to Miles":
            result = val * 0.621371
        elif choice == "Miles to Kilometers":
            result = val / 0.621371
        elif choice == "Celsius to Fahrenheit":
            result = (val * 9/5) + 32
        elif choice == "Fahrenheit to Celsius":
            result = (val - 32) * 5/9
        elif choice == "Kilograms to Pounds":
            result = val * 2.20462
        elif choice == "Pounds to Kilograms":
            result = val / 2.20462
        else:
            output_label.config(text="Invalid conversion type")
            return

        result = round(result, 2)
        output_label.config(text=f"Result: {result}")
        history_box.insert(tk.END, f"{choice}: {val} → {result}\n")

    except ValueError:
        output_label.config(text="Please enter a valid number!")

# Clear history function
def clear_history():
    history_box.delete("1.0", tk.END)
    history_box.insert(tk.END, "Conversion History:\n")

# GUI Setup
root = tk.Tk()
root.title("Unit Converter")
root.geometry("400x450")
root.resizable(False, False)
root.configure(bg=dark_bg)

# Dropdown for conversion types
conversion_choice = ttk.Combobox(root, values=[
    "Kilometers to Miles",
    "Miles to Kilometers",
    "Celsius to Fahrenheit",
    "Fahrenheit to Celsius",
    "Kilograms to Pounds",
    "Pounds to Kilograms"
])
conversion_choice.grid(row=0, column=0, columnspan=2, padx=10, pady=10)
conversion_choice.set("Select Conversion Type")

# Entry for value input
entry = tk.Entry(root, width=20, bg=entry_bg, fg=dark_fg, insertbackground=dark_fg)
entry.grid(row=1, column=0, padx=10, pady=10)


# Convert Button
convert_button = tk.Button(root, text="Convert", command=convert, bg=button_bg, fg=dark_fg)
convert_button.grid(row=1, column=1, padx=10, pady=10)


# Output Label
output_label = tk.Label(root, text="Result: ", font=("Arial", 12), bg=dark_bg, fg=dark_fg)
output_label.grid(row=2, column=0, columnspan=2, padx=10, pady=10)


# History Box
history_box = tk.Text(root, height=10, width=45, bg=entry_bg, fg=dark_fg, insertbackground=dark_fg)
history_box.grid(row=3, column=0, columnspan=2, padx=10, pady=10)
history_box.insert(tk.END, "Conversion History:\n")


# Clear History Button
clear_button = tk.Button(root, text="Clear History", command=clear_history, bg="red", fg="white")
clear_button.grid(row=4, column=0, columnspan=2, pady=10)



# Start GUI
root.mainloop()







