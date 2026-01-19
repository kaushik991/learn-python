import tkinter  # use tkinter module

# Create main window
root = tkinter.Tk()
root.title("Lifetech_rnc")
root.geometry("400x300")             # Set window size
root.configure(bg="#ffb3b3")         # Set background color
root.maxsize(400, 300)               # Set max window size
root.minsize(400, 300)               # Set min window size

# Create and display a label
m1 = tkinter.Label(root, text="Lifetech", bg="#ffb3b3", font=("Arial", 16))
m1.pack()

# Run the Tkinter event loop
root.mainloop()
