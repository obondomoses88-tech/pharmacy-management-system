import tkinter as tk

window = tk.Tk()
window.title("MIRITINIRAIL PHARMACY")
window.geometry("500x600")

tk.Label(window,
         text = "MIRITINIRAIL PHARMACY",
         font = ("Arial", 24, "bold"),
         fg = "red").pack(pady = 10)

#MAIN MENU
tk.Label(window,
         text= "MODULES",
         font = ("Arial", 25, "bold"),
         fg = "green").pack(pady = 10)

#SYSTEM UNITS
units = [
    "ANTIBIOTIC",
    "ANTIDEPRESSANTS",
    "PAIN KILLERS",
    "ANTIHISTAMINE",
    "SALES",
    "REPORTS"
]

def open_antibiotics():
    antibiotics = tk.Toplevel(window)
    antibiotics.title("ANTIBIOTICS")
    antibiotics.geometry("500x600")


def open_anti_depressants():
    anti_depressants = tk.Toplevel(window)
    anti_depressants.title("ANTI DEPRESSANTS")
    anti_depressants.geometry("500x600")

def open_antihistamine():
    antihistamine =tk.Toplevel(window)
    antihistamine.title("ANTIHISTAMINE")
    antihistamine.geometry("500x600")

def open_pain_killers():
    pain_killers = tk.Toplevel(window)
    pain_killers.title("PAIN KILLERS")
    pain_killers.geometry("500x600")

def open_sales():
    sales = tk.Toplevel(window)
    sales.title("SALES")
    sales.geometry("500x600")

def open_reports():
    reports = tk.Toplevel(window)
    reports.title("REPORTS")
    reports.geometry("500x600")


for unit in units:

    if unit == "ANTIBIOTIC":
        action = open_antibiotics

    elif unit == "ANTIDEPRESSANTS":
        action = open_anti_depressants

    elif unit == "ANTIHISTAMINE":
        action = open_antihistamine

    elif unit == "PAIN KILLERS":
        action = open_pain_killers

    elif unit == "SALES":
        action = open_sales

    elif unit == "REPORTS":
        action = open_reports

    else:
        action = None

    tk.Button(window,
              text = unit,
              font = ("Arial", 15, "bold"),
              bg = "lightblue",
              fg = "black",
              width = 25,
              height = 1,
              activebackground = "green",
              command = action).pack(pady = 5)


window.mainloop()