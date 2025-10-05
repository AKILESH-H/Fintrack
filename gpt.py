import tkinter as tk

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("800x600")
root.configure(bg="#F7FAFC")  # background color

# Example Button
btn = tk.Button(root, text="Add Expense",
                bg="#3182CE", fg="white",
                activebackground="#2B6CB0",
                activeforeground="white",
                font=("Segoe UI", 12, "bold"),
                padx=15, pady=8)
btn.pack(pady=20)

# Example Label
lbl = tk.Label(root, text="Total Balance: ₹5000",
               bg="#F7FAFC", fg="#2D3748",
               font=("Segoe UI", 14))
lbl.pack()

root.mainloop()
