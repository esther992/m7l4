from tkinter import *

# Create window
root = Tk()
root.title("Age Calculator App")
root.geometry("400x400")

# Function to calculate interest
def calculate():
    principal = float(entry1.get())
    time = float(entry2.get())
    rate = float(entry3.get())

    # Simple Interest
    si = (principal * time * rate) / 100

    # Compound Interest
    amount = principal * (1 + rate / 100) ** time
    ci = amount - principal

    result.config(text="Simple Interest = " + str(round(si, 2)) +
                  "\nCompound Interest = " + str(round(ci, 2)))

# Heading
Label(root, text="Interest Calculator", font=("Arial", 14)).pack(pady=10)

# Frame for labels and entries
frame = Frame(root)
frame.pack()

Label(frame, text="Principal").grid(row=0, column=0, padx=10, pady=5)
entry1 = Entry(frame)
entry1.grid(row=0, column=1)

Label(frame, text="Time (Years)").grid(row=1, column=0, padx=10, pady=5)
entry2 = Entry(frame)
entry2.grid(row=1, column=1)

Label(frame, text="Rate (%)").grid(row=2, column=0, padx=10, pady=5)
entry3 = Entry(frame)
entry3.grid(row=2, column=1)

# Button
Button(root, text="Calculate", command=calculate).pack(pady=15)

# Result
result = Label(root, text="", fg="blue")
result.pack()

root.mainloop()