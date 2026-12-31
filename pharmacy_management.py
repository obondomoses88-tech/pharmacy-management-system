import tkinter as tk

window = tk.Tk()
window.title("MIRITINIRAIL PHARMACY")
window.geometry("500x600")
window.configure(bg = "orange")

tk.Label(window,
         text = "MIRITINIRAIL PHARMACY",
         font = ("Arial", 24, "bold"),bg="orange",
         fg = "red").pack(pady = 10)

#MAIN MENU
tk.Label(window,
         text= "MODULES",
         font = ("Arial", 25, "bold"),bg="orange",
         fg = "maroon").pack(pady = 10)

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
    antibiotics.configure(bg="orange")

    tk.Label(antibiotics, text = "ANTIBIOTIC REGISTRATION",
             font = ("Arial", 18, "bold"),
             fg = "blue", bg= "orange").pack(pady = 20)

    tk.Label(antibiotics, text = "MEDICINE NAME: ", font = ("Arial", 12, "bold"),fg = "green", bg = "orange").pack(pady = 5)
    medicine_entry = tk.Entry(antibiotics)
    medicine_entry.pack(pady = 5)

    tk.Label(antibiotics, text = "BATCH NUMBER: ", font = ("Arial", 12, "bold"), fg = "green", bg = "orange").pack(pady = 5)
    batch_entry = tk.Entry(antibiotics)
    batch_entry.pack(pady = 5)

    tk.Label(antibiotics, text = "BUYING PRICE: ", font =("Arial", 12, "bold"), fg = "green", bg="orange").pack(pady=5)
    purchase_entry = tk.Entry(antibiotics)
    purchase_entry.pack(pady = 5)

    tk.Label(antibiotics, text = "SELLING PRICE: ", font = ("Arial", 12, "bold"), fg="green", bg= "orange").pack(pady = 5)
    selling_entry =tk.Entry(antibiotics)
    selling_entry.pack(pady = 5)


    results = tk.Label(antibiotics, text = "",
                       font = ("Arial", 10, "bold"),
                       fg = "green")
    results.pack(pady = 5)

    def register_medicine():
        medicine = medicine_entry.get()
        batch = batch_entry.get()
        purchases = purchase_entry.get()
        sales = selling_entry.get()

        if medicine == "" or batch == "" or purchases == "" or sales == "" :
            results.config(
                text = "Please fill in all fields",
                fg="red"
            )
            return
        results.config(text = f"Registered : {medicine}, Batch: {batch}, Purchases : {purchases},"
                              f" sales: {sales}",
                       fg="green")
    tk.Button(antibiotics, text = "REGISTER MEDICINE",
              font =("Arial", 12, "bold"),
              fg = "light blue",
              command =register_medicine).pack(pady = 10)


def open_anti_depressants():
    anti_depressants = tk.Toplevel(window)
    anti_depressants.title("ANTI DEPRESSANTS")
    anti_depressants.geometry("500x600")
    anti_depressants.configure(bg="orange")

    tk.Label(anti_depressants, text = "ANTI DEPRESSANTS REGISTRATION",
             font = ("Arial", 18, "bold"),
             fg="blue", bg = "orange").pack(pady = 5)

    tk.Label(anti_depressants, text = "MEDICINE NAME: ",
             font = ("Arial", 15, "bold"),fg="blue",
             bg = "orange").pack(pady = 5)
    medicine_entry = tk.Entry(anti_depressants)
    medicine_entry.pack(pady = 5)

    tk.Label(anti_depressants,
             text = "BATCH NUMBER:  ",
             font = ("Arial", 15, "bold"),
             fg = "blue", bg="orange").pack(pady = 5)
    batch_entry =tk.Entry(anti_depressants)
    batch_entry.pack(pady = 5)

    tk.Label(anti_depressants,
             text="PURCHASE PRICE: ",
             font=("Arial", 15,"bold"),fg="blue",
             bg="orange").pack(pady=5)
    purchase_entry = tk.Entry(anti_depressants)
    purchase_entry.pack(pady=5)

    tk.Label(anti_depressants, text = "SELLING PRICE",
             font=("Arial", 15, "bold"), fg="blue",
             bg="orange").pack(pady=5)
    selling_entry = tk.Entry(anti_depressants)
    selling_entry.pack(pady=5)

    results = tk.Label(anti_depressants, text = "", font = ("Arial", 8, "bold"), fg = "green")
    results.pack(pady = 5)

    def register_medicine():
        medicine = medicine_entry.get()
        batch = batch_entry.get()
        purchase = purchase_entry.get()
        sales = selling_entry.get()

        if medicine == "" or batch == "" or purchase == "" or sales == "":
            results.configure(
                text = "Please fill in all fields",
                fg = "red"
            )
            return
        results.configure(
            text = f"Registered : {medicine}, Batch: {batch}, Purchase: {purchase}, "
                                f"Sales: {sales}",
                         fg ="red"
            )

    tk.Button(anti_depressants, text = "REGISTER MEDICINE", font = ("Arial", 12 , "bold"),
              fg = "Light blue", command = register_medicine).pack(pady = 10)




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