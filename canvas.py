import tkinter as tk

root = tk.Tk()
root.title("CGP Assignment - Designed Canvas")
root.geometry("500x400")

canvas = tk.Canvas(root, width=500, height=400, bg="#f2f2f2")
canvas.pack()

canvas.create_rectangle(0, 0, 500, 60, fill="#4a90e2", outline="")


canvas.create_text(250, 30, text="My Shapes Canvas", fill="white", font=("Arial", 16, "bold"))


canvas.create_rectangle(60, 100, 160, 200, fill="#ff6b6b", outline="black")


canvas.create_oval(300, 100, 400, 200, fill="#2ecc71", outline="black")


canvas.create_line(60, 250, 400, 250, width=4, fill="#333333")

canvas.create_text(
    250, 340,
    text="CATAMORA DAVID MICHAEL H.",
    font=("Arial", 14, "bold"),
    fill="#333333"
)

root.mainloop()