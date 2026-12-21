"""Робота 11: калькулятор з подіями (Enter, Esc, захист від помилок)."""
import tkinter as tk

vikno = tk.Tk()
vikno.title("Калькулятор")

tk.Label(vikno, text="Перше:").grid(row=0, column=0, sticky="e", padx=8, pady=4)
pole_a = tk.Entry(vikno, width=14)
pole_a.grid(row=0, column=1, padx=8)

tk.Label(vikno, text="Друге:").grid(row=1, column=0, sticky="e", padx=8, pady=4)
pole_b = tk.Entry(vikno, width=14)
pole_b.grid(row=1, column=1, padx=8)

operatsiia = tk.StringVar(value="+")
ramka = tk.Frame(vikno)
ramka.grid(row=2, column=0, columnspan=2)
for znak in ("+", "−", "×", "÷"):
    tk.Radiobutton(ramka, text=znak, variable=operatsiia, value=znak).pack(side="left", padx=4)

rez = tk.StringVar(value="—")
rezultat = tk.Label(vikno, textvariable=rez, font=("Segoe UI", 16, "bold"))
rezultat.grid(row=4, column=0, columnspan=2, pady=6)


def porakhuvaty(podiia=None):
    try:
        a = float(pole_a.get().replace(",", "."))
        b = float(pole_b.get().replace(",", "."))
    except ValueError:
        rez.set("це не число")
        return
    znak = operatsiia.get()
    try:
        if znak == "+":
            rez.set(a + b)
        elif znak == "−":
            rez.set(a - b)
        elif znak == "×":
            rez.set(a * b)
        elif znak == "÷":
            if b == 0:
                rez.set("на нуль ділити не можна")
                return
            rez.set(a / b)
        else:
            rez.set("невідома операція")
    except ZeroDivisionError:
        rez.set("на нуль ділити не можна")


def ochystyty(podiia=None):
    pole_a.delete(0, "end")
    pole_b.delete(0, "end")
    rez.set("—")


tk.Button(vikno, text="Порахувати", command=porakhuvaty).grid(row=3, column=0, columnspan=2, pady=4)

pole_a.bind("<Return>", porakhuvaty)
pole_b.bind("<Return>", porakhuvaty)
vikno.bind("<Escape>", ochystyty)

vikno.mainloop()
