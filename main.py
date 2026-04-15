# main.py
# Entry point of the application
# Run this file to start the app

import tkinter as tk
from gui import App
# import our FinanceApp blueprint from gui.py

root = tk.Tk()
# create the main window

app = App(root)
# build the entire app using our blueprint

root.mainloop()
# keep the window open and listen for user actions