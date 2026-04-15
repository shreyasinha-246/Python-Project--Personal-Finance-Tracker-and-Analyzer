import tkinter as tk
from tkinter import messagebox
import database as db
import charts

BG = "#121212"
FG = "#ffffff"
BOX = "#1e1e1e"
BTN = "#2a2a2a"
FONT = ("Arial", 12)

class App:
    def __init__(self, root):
        root.title("Finance Tracker")
        root.geometry("700x500")
        root.config(bg=BG)

        menu = tk.Frame(root,bg=BTN,width=120)
        menu.pack(side="left",fill="y")

        self.main = tk.Frame(root,bg=BG)
        self.main.pack(side="right",expand=True,fill="both")

        for t,c in [("Home",self.home),("Add",self.add),("History",self.history),("Chart",charts.show_bar_chart)]:
            tk.Button(menu,text=t,command=c,bg=BTN,fg=FG,font=FONT).pack(fill="x",pady=2)

        self.home()

    def clear(self):
        for w in self.main.winfo_children():
            w.destroy()

    def box(self,title):
        f = tk.Frame(self.main,bg=BOX,bd=1,relief="solid",padx=10,pady=10)
        f.pack(fill="x",padx=20,pady=10)
        tk.Label(f,text=title,bg=BOX,fg="#4da6ff",font=("Arial",14,"bold")).pack(anchor="w")
        return f

    def home(self):
        self.clear()
        inc,exp,bal = db.get_summary()

        b = self.box("Dashboard")

        tk.Label(b,text=f"Income : ₹{inc}",bg=BOX,fg="#4da6ff",font=FONT).pack(anchor="w")
        tk.Label(b,text=f"Expense : ₹{exp}",bg=BOX,fg="#ff7a7a",font=FONT).pack(anchor="w")
        tk.Label(b,text=f"Balance : ₹{bal}",bg=BOX,fg="#cccccc",font=FONT).pack(anchor="w")

    def add(self):
        self.clear()
        b = self.box("Add Transaction")

        tk.Label(b,text="Amount",bg=BOX,fg=FG).pack(anchor="w")
        amt = tk.Entry(b)
        amt.pack(fill="x")

        tk.Label(b,text="Category",bg=BOX,fg=FG).pack(anchor="w")
        cat = tk.Entry(b)
        cat.pack(fill="x")

        t = tk.StringVar(value="Expense")

        tk.Radiobutton(b,text="Expense",variable=t,value="Expense",bg=BOX,fg=FG).pack(anchor="w")
        tk.Radiobutton(b,text="Income",variable=t,value="Income",bg=BOX,fg=FG).pack(anchor="w")

        def save():
            try:
                db.add_transaction(float(amt.get()),cat.get(),t.get())
                messagebox.showinfo("Saved","Transaction added")
                self.home()
            except:
                messagebox.showerror("Error","Invalid input")

        tk.Button(b,text="Save",command=save,bg=BTN,fg=FG).pack(pady=8)

    def history(self):
        self.clear()
        b = self.box("Transaction History")

        for t in db.get_all_transactions():
            txt = f"{t['category']}  ₹{t['amount']}  ({t['type']})"
            tk.Label(b,text=txt,bg=BOX,fg=FG).pack(anchor="w")