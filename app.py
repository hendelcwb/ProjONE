#Code by MetaPython
import tkinter as tk
from view.customer_view import CustomerView

if __name__ == "__main__":
    root = tk.Tk()
    app = CustomerView(root)
    root.mainloop()