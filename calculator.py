import tkinter as tk


window = tk.Tk()

window.title("Simple Calculator")

window.geometry("400x250")


# First Number

first_number_label = tk.Label(window, text="First Number")
first_number_label.grid(row=0, column=0)

first_number_entry = tk.Entry(window)
first_number_entry.grid(row=0, column=1)


# Second Number

second_number_label = tk.Label(window, text="Second Number")
second_number_label.grid(row=1, column=0)

second_number_entry = tk.Entry(window)
second_number_entry.grid(row=1, column=1)


# Solution

solution_label = tk.Label(window, text="Solution")
solution_label.grid(row=2, column=0)

solution_entry = tk.Entry(window)
solution_entry.grid(row=2, column=1)


# Addition Function

def add_numbers():

    first_number = float(first_number_entry.get())

    second_number = float(second_number_entry.get())

    answer = first_number + second_number

    solution_entry.delete(0, tk.END)

    solution_entry.insert(0, answer)


# Subtraction Function

def subtract_numbers():

    first_number = float(first_number_entry.get())

    second_number = float(second_number_entry.get())

    answer = first_number - second_number

    solution_entry.delete(0, tk.END)

    solution_entry.insert(0, answer)


# Multiplication Function

def multiply_numbers():

    first_number = float(first_number_entry.get())

    second_number = float(second_number_entry.get())

    answer = first_number * second_number

    solution_entry.delete(0, tk.END)

    solution_entry.insert(0, answer)


# Division Function

def divide_numbers():

    first_number = float(first_number_entry.get())

    second_number = float(second_number_entry.get())

    if second_number == 0:

        solution_entry.delete(0, tk.END)

        solution_entry.insert(0, "Cannot divide by zero")

        return

    answer = first_number / second_number

    solution_entry.delete(0, tk.END)

    solution_entry.insert(0, answer)


# Add Button

add_button = tk.Button(
    window,
    text="Add",
    command=add_numbers
)

add_button.grid(row=3, column=0)


# Subtract Button

subtract_button = tk.Button(
    window,
    text="Subtract",
    command=subtract_numbers
)

subtract_button.grid(row=3, column=1)


# Multiply Button

multiply_button = tk.Button(
    window,
    text="Multiply",
    command=multiply_numbers
)

multiply_button.grid(row=4, column=0)


# Divide Button

divide_button = tk.Button(
    window,
    text="Divide",
    command=divide_numbers
)

divide_button.grid(row=4, column=1)


window.mainloop()