import tkinter as tk
import random

def wuerfeln():
    try:
        anzahl = int(eingabe.get())
        ergebnisse = [str(random.randint(1, 6)) for _ in range(anzahl)]
        ausgabe.config(text=" , ".join(ergebnisse))
    except ValueError:
        ausgabe.config(text="Bitte eine gültige Zahl eingeben.")

fenster = tk.Tk()
fenster.title("Würfelsimulator")

tk.Label(fenster, text="Anzahl der Würfe:").pack()
eingabe = tk.Entry(fenster)
eingabe.pack()

tk.Button(fenster, text="Würfeln!", command=wuerfeln).pack()
ausgabe = tk.Label(fenster, text="")
ausgabe.pack()

fenster.mainloop()
