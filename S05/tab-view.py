import customtkinter as ctk

# -------------------- Functions --------------------
def add_numbers():
    try:
        n1 = float(entry_num1.get())
        n2 = float(entry_num2.get())
        result_label.configure(text=f"Result: {n1 + n2}")
    except ValueError:
        result_label.configure(text="Enter valid numbers")

def convert_temp():
    try:
        c = float(entry_celsius.get())
        f = (c * 9/5) + 32
        temp_result.configure(text=f"{c} °C = {f:.1f} °F")
    except ValueError:
        temp_result.configure(text="Enter valid number")

# -------------------- UI --------------------
root = ctk.CTk()
root.title("Simple Tabs")
root.geometry("400x300")

tabview = ctk.CTkTabview(root, width=380, height=280, corner_radius=15)
tabview.pack(padx=10, pady=10, fill="both", expand=True)

tab1 = tabview.add("Calculator")
tab2 = tabview.add("Temperature")
tab3 = tabview.add("About")

# ---- تب 1: ماشین حساب ----
entry_num1 = ctk.CTkEntry(tab1, placeholder_text="First number")
entry_num1.pack(pady=5)

entry_num2 = ctk.CTkEntry(tab1, placeholder_text="Second number")
entry_num2.pack(pady=5)

add_button = ctk.CTkButton(tab1, text="Add", command=add_numbers)
add_button.pack(pady=5)

result_label = ctk.CTkLabel(tab1, text="Result: ")
result_label.pack(pady=5)

# ---- تب 2: تبدیل دما ----
entry_celsius = ctk.CTkEntry(tab2, placeholder_text="Enter °C")
entry_celsius.pack(pady=5)

convert_button = ctk.CTkButton(tab2, text="Convert to Fahrenheit", command=convert_temp)
convert_button.pack(pady=5)

temp_result = ctk.CTkLabel(tab2, text="Result: ")
temp_result.pack(pady=5)

# ---- تب 3: درباره ----
about_label = ctk.CTkLabel(tab3, text="📌 Simple App with Tabs\nMade using CustomTkinter")
about_label.pack(expand=True)

# -------------------- Run --------------------
root.mainloop()
